# Subject adapters

RecallForge keeps question format and scoring tied to the subject. Use the supplied material and a subject rubric to decide which formats are appropriate.

| Subject family | Useful practice | Scoring evidence |
| --- | --- | --- |
| Mathematics, statistics, engineering | derivation, numeric, calculation, graph interpretation | formula choice, assumptions, substitutions, intermediate steps, units, precision, conclusion |
| Computer science | code reading, debugging, complexity, execution when available | behavior, edge cases, complexity argument, test output, language/runtime constraints |
| History, politics, philosophy | timeline recall, comparison, causal explanation, source-bounded essay | chronology, concept boundary, evidence, causal link, counterargument |
| Biology, agriculture, chemistry, laboratory courses | mechanism, experimental design, image/material analysis, data interpretation | variables, control, procedure, observations, inference, uncertainty, domain terminology |
| Languages and writing | retrieval, translation, revision, free response | meaning, register, grammar target, rubric criteria, alternate valid expression |

The Python `QuizQuestion` supports typed accepted answers, numeric tolerance, and explicit rubric criteria. Objective types have deterministic local checks. Code execution and open-ended academic judgment stay with a capable host unless a task-specific validator and rubric are supplied.

To add an adapter, define its question types, evidence requirements, grading rubric, partial-credit rules, error taxonomy, and variation strategy. Add a self-authored fixture and behavioral test. Never turn the entire subject into multiple choice for implementation convenience.
