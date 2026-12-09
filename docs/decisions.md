# Decisions

- D-001: Dispatch runs on FastAPI, not Flask, for typed request validation.
- D-002: Carrier CMT is paused until its SLA misses are resolved (ops ticket #2).
- D-003: Money is stored and computed as integer cents. Floats caused rounding disputes with carriers in 2025.
