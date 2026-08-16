# Implementation Roadmap: Timed-Feynman Backend Telemetry & Logic

## Phase 1: Investigation & Design (Current - Complete)
- [x] Codebase search for decay models, pop-quiz mechanisms, and telemetry sinks.
- [x] Analysis of `test_area4_decay_poti_edge_cases.py` and edge case requirements.
- [x] Technical design for explicit timed-Feynman mode and distinct telemetry event.
- [x] Comprehensive documentation in `analysis.md` and `handoff.md`.

## Phase 2: Core Engine Implementation (Planned)
- [ ] Implement `src/engines/retention_decay.py`.
- [ ] Implement `src/engines/poti_evaluator.py`.
- [ ] Implement `src/telemetry/events.py` and `src/telemetry/logger.py`.

## Phase 3: API & Route Wiring (Planned)
- [ ] Implement `src/schemas/feynman.py`.
- [ ] Implement `src/api/routes/reflection.py`.
- [ ] Register routes in main FastAPI application router.

## Phase 4: Automated Testing & Validation (Planned)
- [ ] Implement unit and integration tests in `tests/test_decay_poti_feynman.py`.
- [ ] Extend `test_area4_decay_poti_edge_cases.py` to assert distinct telemetry emission.
