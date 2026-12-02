from __future__ import annotations

import argparse
import json

from .events import EventType, make_event
from .state import LearningState, apply_events, compact_snapshot


def add_interaction_parser(subparsers) -> None:
    parser = subparsers.add_parser("interaction", help="emit and reduce RecallForge learning events")
    actions = parser.add_subparsers(dest="action", required=True)

    emit = actions.add_parser("emit", help="emit one copyable event envelope")
    emit.add_argument("event_type", choices=[event.value for event in EventType])
    emit.add_argument("--session", required=True)
    emit.add_argument("--mode", default="practice")
    emit.add_argument("--question")
    emit.add_argument("--card")
    emit.add_argument("--payload", default="{}", help="JSON object")
    emit.set_defaults(func=command_interaction)

    reduce_parser = actions.add_parser("reduce", help="reduce JSONL events into a compact snapshot")
    reduce_parser.add_argument("events", help="path to an event JSONL file")
    reduce_parser.add_argument("--course", default="")
    reduce_parser.add_argument("--subject", default="")
    reduce_parser.set_defaults(func=command_interaction)


def command_interaction(args) -> None:
    if args.action == "emit":
        payload = json.loads(args.payload)
        event = make_event(
            args.event_type,
            session_id=args.session,
            mode=args.mode,
            question_id=args.question,
            card_id=args.card,
            payload=payload,
        )
        print(json.dumps(event.to_dict(), ensure_ascii=False))
        return

    state = LearningState(session_id="", course_id=args.course, subject=args.subject)
    with open(args.events, encoding="utf-8") as stream:
        events = [json.loads(line) for line in stream if line.strip()]
    apply_events(state, events)
    print(json.dumps(compact_snapshot(state), ensure_ascii=False, indent=2))
