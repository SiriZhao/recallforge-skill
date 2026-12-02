# Interactive components

The host capability report decides how a component is rendered.

| Component | Structured interaction | Text fallback |
| --- | --- | --- |
| Quiz | select or enter, submit, navigate, grade | numbered answer plus an event block |
| Flashcard | flip, rate, next | `front → answer → rating` event block |
| Dashboard | live counters from returned events | compact progress table |
| Wrongbook | filter, retry, mark resolved, create variation | topic and mistake filters in a command block |
| Exam workspace | fixed paper, delayed feedback, final submit | numbered paper with a separate submission block |

Every user action should return an event with a session id and event id. If the host renders a control without returning its result to the model, keep the state unchanged and ask for the structured submission.
