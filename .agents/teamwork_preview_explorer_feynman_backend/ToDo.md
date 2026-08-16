# ToDo List: Timed-Feynman Backend Telemetry & Logic

## Immediate Next Steps (For Implementation Worker)
1. **Engine Logic**:
   - [ ] Implement `src/engines/retention_decay.py` (`compute_retention`, `compute_feynman_stability_boost`, `apply_feynman_retention_update`).
   - [ ] Implement `src/engines/poti_evaluator.py` (`calculate_poti_score`, `evaluate_explanation`).
2. **Telemetry Subsystem**:
   - [ ] Implement `src/telemetry/events.py` (`TimedFeynmanTelemetryEvent`, `AmbientPopQuizTelemetryEvent`).
   - [ ] Implement `src/telemetry/logger.py` with async Redpanda producer bindings.
3. **API & Schemas**:
   - [ ] Implement `src/schemas/feynman.py` (Pydantic models for request/response payloads).
   - [ ] Implement `src/api/routes/reflection.py` (`/start`, `/submit`, `/history`).
4. **Test Suites**:
   - [ ] Create `tests/test_decay_poti_feynman.py` validating math, stability boost, and telemetry logs.
   - [ ] Verify full test suite passes with `python -m unittest`.
