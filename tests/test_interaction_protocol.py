from __future__ import annotations

import json
from pathlib import Path

import pytest

from recallforge.interaction.events import EventType, make_event, validate_event
from recallforge.interaction import dashboard_data, filter_entries, record_retest
from recallforge.interaction.engine import QuizSession
from recallforge.interaction.flashcards import Flashcard, due_cards, export_tsv
from recallforge.interaction.host import CapabilityStatus, HostCapabilities, text_fallback
from recallforge.interaction.profiles import load_profile
from recallforge.interaction.state import LearningState, apply_event, compact_snapshot, state_from_snapshot
from recallforge.models import QuizQuestion, StudentModel, TopicMastery
from recallforge.tutor.grading import grade_answer
from recallforge.student.sessions import AnswerResult, record_answer


ROOT = Path(__file__).resolve().parent.parent


def test_event_validation_and_duplicate_replay_are_idempotent():
    event = make_event(
        EventType.ANSWER_GRADED,
        session_id="s1",
        question_id="Q1",
        payload={"correct": True, "score": 1, "max_score": 1, "topic_id": "t1"},
        event_id="evt-fixed",
    )
    assert validate_event(event).event_id == "evt-fixed"
    state = LearningState(session_id="s1")
    apply_event(state, event)
    apply_event(state, event)
    assert state.attempted_count == 1
    assert state.correct_count == 1
    assert state.score_percent() == 100


def test_exam_submission_is_recorded_without_pre_submission_feedback():
    state = LearningState(session_id="exam-1", mode="exam")
    event = make_event(EventType.EXAM_SUBMITTED, session_id="exam-1", mode="exam", payload={"answered_count": 2})
    apply_event(state, event)
    assert state.exam["submitted"] is True
    assert state.exam["answered_count"] == 2


def test_chapter_gate_is_strictly_above_85():
    state = LearningState(session_id="s1", chapter_id="ch1")
    apply_event(state, make_event(EventType.CHAPTER_ASSESSED, session_id="s1", payload={"chapter_id": "ch1", "score": 86}))
    assert state.chapter_passed("ch1")
    state2 = LearningState(session_id="s2", chapter_id="ch1")
    apply_event(state2, make_event(EventType.CHAPTER_ASSESSED, session_id="s2", payload={"chapter_id": "ch1", "score": 85}))
    apply_event(state2, make_event(EventType.CHAPTER_PASSED, session_id="s2", payload={"chapter_id": "ch1", "score": 85}))
    assert not state2.chapter_passed("ch1")


def test_snapshot_round_trip_is_compact_and_rehydratable():
    state = LearningState(session_id="s1", course_id="stats", subject="生物统计", chapter_id="ch1")
    apply_event(state, make_event(EventType.MISTAKE_RECORDED, session_id="s1", question_id="Q1", payload={"mistake_id": "Q1"}))
    snapshot = compact_snapshot(state)
    assert "question_text" not in json.dumps(snapshot, ensure_ascii=False)
    restored = state_from_snapshot(snapshot)
    assert restored.course_id == "stats"
    assert restored.wrongbook_ids == ["Q1"]


def test_flashcard_rating_and_tsv_export():
    card = Flashcard(card_id="c1", front="定义", back="Definition", topic_id="t1")
    card.rate("good")
    assert card.interval_days >= 1
    assert card.due_date
    tsv = export_tsv([card])
    assert "front\tback\ttags" in tsv
    assert "recallforge" in tsv
    assert due_cards([card], today=__import__("datetime").date.fromisoformat(card.due_date)) == [card]


def test_card_rating_event_updates_snapshot_and_due_queue():
    state = LearningState(session_id="s1")
    rated = make_event(EventType.CARD_RATED, session_id="s1", card_id="c1", payload={"rating": "good", "next_review_date": "2026-12-03", "interval_days": 2})
    apply_event(state, rated)
    assert state.cards["c1"]["rating"] == "good"
    assert state.pending_reviews == [{"card_id": "c1", "next_review_date": "2026-12-03"}]


def _question(question_type: str, **kwargs) -> QuizQuestion:
    return QuizQuestion(
        question_id=f"Q-{question_type}",
        topic_id="t1",
        topic_name="Topic",
        question_type=question_type,
        level=2,
        question_text="Answer this",
        **kwargs,
    )


def test_objective_question_types_and_partial_credit():
    assert grade_answer(_question("multi_select", correct_answer='["A", "C"]'), "A,C").score == 1
    assert grade_answer(_question("multi_select", correct_answer='["A", "C"]'), "A").score == 0.5
    assert grade_answer(_question("multi_select", correct_answer='["A", "C"]'), "A,B").score == 0
    assert grade_answer(_question("numeric", correct_answer="3.14", numeric_tolerance=0.01), "3.145").correct
    assert grade_answer(_question("true_false", correct_answer="false"), "false").correct
    assert grade_answer(_question("sort", correct_answer='["1", "2", "3"]'), "1, 2, 3").correct
    assert grade_answer(_question("match", correct_answer='{"A":"1","B":"2"}'), '{"A":"1","B":"2"}').correct


def test_written_rubric_returns_observable_partial_score():
    question = _question(
        "short_answer",
        correct_answer="",
        rubric=[
            {"id": "definition", "keywords": ["random assignment"], "points": 2},
            {"id": "control", "keywords": ["control group"], "points": 1},
        ],
    )
    result = grade_answer(question, "Random assignment helps balance groups.")
    assert result.score == pytest.approx(2 / 3)
    assert result.correct is False


def test_partial_credit_reaches_persistent_mastery_model():
    from recallforge.student.sessions import AnswerResult, record_answer
    from recallforge.student.mastery import compute_mastery

    model = StudentModel(course_id="stats")
    answer = AnswerResult(topic_id="t1", correct=False, score=0.5, mistake_type="condition_omitted")
    record_answer(model, answer, today="2026-12-02")
    mastery = model.topics["t1"]
    assert mastery.accuracy == 0
    assert mastery.score_mean == 0.5
    assert mastery.points_earned == 0.5
    assert mastery.points_available == 1
    assert model.review_history[-1]["score"] == 0.5
    assert compute_mastery(mastery).mastery_score > 0


def test_old_mastery_state_is_migrated_when_partial_credit_arrives():
    legacy_topic = TopicMastery(topic_id="t1", questions_attempted=2, accuracy=0.5, wrong_count=1)
    model = StudentModel(course_id="stats", topics={"t1": legacy_topic})
    record_answer(model, AnswerResult(topic_id="t1", correct=True), today="2026-12-02")
    mastery = model.topics["t1"]
    assert mastery.points_available == 3
    assert mastery.points_earned == 2
    assert mastery.score_mean == pytest.approx(2 / 3)


def test_mastery_stays_provisional_until_independent_variation_evidence():
    from recallforge.student.sessions import AnswerResult, record_answer

    model = StudentModel(course_id="stats")
    for index in range(3):
        record_answer(
            model,
            AnswerResult(topic_id="t1", correct=True, difficulty=3, is_new_form=index > 0, score=1),
            today="2026-12-02",
        )
    assert model.topics["t1"].evidence_status == "stable"
    record_answer(model, AnswerResult(topic_id="t1", correct=False, mistake_type="condition_omitted"), today="2026-12-02")
    assert model.topics["t1"].evidence_status == "weak"


def test_exam_hides_grading_until_final_submission():
    question = _question("multiple_choice", correct_answer="B", options=["A", "B"], max_score=5)
    session = QuizSession(session_id="exam", questions=[question], mode="exam")
    session.mark_for_review(question.question_id)
    navigation = session.navigate(question_id=question.question_id)
    assert navigation.payload["marked_for_review"] is True
    submitted = session.submit(question.question_id, "B")
    assert len(submitted) == 1
    assert submitted[0].event_type == EventType.ANSWER_SUBMITTED.value
    with pytest.raises(ValueError, match="before submission"):
        apply_event(LearningState(session_id="exam"), make_event(EventType.ANSWER_GRADED, session_id="exam", mode="exam", question_id=question.question_id, payload={"correct": True, "score": 5, "max_score": 5}))
    final = session.submit_exam()
    assert final.payload["feedback_policy"] == "after_submit"
    graded = session.grade_submitted_exam()
    assert len(graded) == 1 and graded[0].payload["score"] == 5
    with pytest.raises(ValueError, match="already submitted"):
        session.submit(question.question_id, "A")


def test_submission_retry_uses_stable_ids_and_conflicting_retry_fails():
    question = _question("multiple_choice", correct_answer="B", options=["A", "B"])
    session = QuizSession(session_id="practice", questions=[question])
    first = session.submit(question.question_id, "B", submission_id="client-submit-1")
    retry = session.submit(question.question_id, "B", submission_id="client-submit-1")
    assert [event.event_id for event in first] == [event.event_id for event in retry]
    with pytest.raises(ValueError, match="different answer"):
        session.submit(question.question_id, "A", submission_id="client-submit-1")


def test_chapter_assessment_records_failure_without_passing():
    session = QuizSession(session_id="chapter", questions=[_question("numeric", correct_answer="1")])
    result = session.assess_chapter(85, chapter_id="ch1")
    assert result.event_type == EventType.CHAPTER_ASSESSED.value
    assert result.payload["passed"] is False


def test_dashboard_and_wrongbook_retest_use_recorded_data():
    state = LearningState(session_id="s1", subject="Statistics")
    apply_event(state, make_event(EventType.ANSWER_GRADED, session_id="s1", question_id="Q1", payload={"correct": False, "score": 0.5, "max_score": 1, "topic_id": "t1"}))
    apply_event(state, make_event(EventType.MISTAKE_RECORDED, session_id="s1", question_id="Q1", payload={"mistake_id": "Q1"}))
    data = dashboard_data(state)
    assert data["attempted_count"] == 1
    assert data["accuracy_percent"] == 0
    assert data["wrongbook_count"] == 1
    entries = [{"topic_id": "t1", "diagnosis": "unit_error"}, {"topic_id": "t2", "diagnosis": "concept_gap"}]
    filtered = filter_entries(entries, topic_id="t1")
    assert len(filtered) == 1
    retested = record_retest(filtered[0], correct=True, question_id="VAR-1")
    assert retested["resolved"] is True
    assert retested["retest_history"][0]["question_id"] == "VAR-1"


def test_host_capability_model_and_text_fallback():
    host = HostCapabilities(host="plain-chat", capabilities={"form_input": CapabilityStatus.UNSUPPORTED.value})
    assert host.render_strategy() == "structured_text"
    event = make_event(EventType.ANSWER_SUBMITTED, session_id="s1", question_id="Q1", payload={"answer": "42"})
    fallback = text_fallback(event)
    assert "event_id:" in fallback and "answer: 42" in fallback


def test_profiles_are_real_config_and_preserve_strict_gate():
    profile = load_profile(ROOT / "skill" / "recallforge" / "profiles" / "default.json")
    assert profile.chapter_passes(85) is False
    assert profile.chapter_passes(85.1) is True
    with pytest.raises(ValueError):
        profile.merged({"chapter_pass_threshold": 101})


def test_interaction_schemas_are_valid_json():
    from jsonschema import validate

    schema_names = (
        "interactive_event.schema.json",
        "learning_state.schema.json",
        "host_capabilities.schema.json",
        "profile.schema.json",
        "flashcard.schema.json",
        "exam_workspace.schema.json",
    )
    for name in schema_names:
        data = json.loads((ROOT / "schemas" / name).read_text(encoding="utf-8"))
        assert data["$schema"].startswith("https://json-schema.org/")

    event = make_event(EventType.ANSWER_SUBMITTED, session_id="s1", question_id="Q1", payload={"answer": "A"}).to_dict()
    validate(event, json.loads((ROOT / "schemas" / "interactive_event.schema.json").read_text(encoding="utf-8")))
    snapshot = compact_snapshot(LearningState(session_id="s1"))
    validate(snapshot, json.loads((ROOT / "schemas" / "learning_state.schema.json").read_text(encoding="utf-8")))
    profile = json.loads((ROOT / "skill" / "recallforge" / "profiles" / "default.json").read_text(encoding="utf-8"))
    validate(profile, json.loads((ROOT / "schemas" / "profile.schema.json").read_text(encoding="utf-8")))

    question = QuizQuestion(question_id="Q1", topic_id="t1", topic_name="T", question_type="numeric", level=1, question_text="2+2", correct_answer="4")
    question_data = question.__dict__
    validate(question_data, json.loads((ROOT / "schemas" / "quiz_question.schema.json").read_text(encoding="utf-8")))
    card = Flashcard(card_id="c1", front="Front", back="Back").to_dict()
    validate(card, json.loads((ROOT / "schemas" / "flashcard.schema.json").read_text(encoding="utf-8")))
    exam = {
        "exam_version": "EXAM-ORIG-1",
        "session_id": "s1",
        "status": "submitted",
        "feedback_policy": "after_submit",
        "questions": [{"question_id": "ORIG-1", "points": 1, "source_class": "original", "submitted": True, "marked_for_review": False}],
    }
    validate(exam, json.loads((ROOT / "schemas" / "exam_workspace.schema.json").read_text(encoding="utf-8")))
