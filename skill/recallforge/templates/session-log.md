# Session event log

Record one structured event per returned answer, hint, card rating, wrongbook
entry, review schedule, or exam transition. Keep the event id stable if a host
retries a submission so the reducer can ignore duplicates.
