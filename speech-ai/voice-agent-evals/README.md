# Voice agent evaluation — offline baseline

A small, inspectable deterministic baseline for evaluating task completion, context retention, tool validation, and session isolation using fictional support records.

```mermaid
flowchart LR
  U[User turn] --> A[Session state]
  A --> V[Tool validation]
  V --> D[Fictional order store]
  D --> R[Response]
  A --> T[Structured trace]
  V --> T
  R --> T
```

Run with Python 3.10+:

```bash
python -m unittest -v
```

This directory is an offline baseline, not an authenticated ElevenLabs integration. The fuller FastAPI and audio streaming implementation is being kept separately until its source can be published. No live audio quality or latency results are claimed.
