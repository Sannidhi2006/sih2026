# Technical Requirements Document (TRD): Timed-Feynman Backend Telemetry & Logic

## 1. Technical Stack & Architecture
- **Framework**: FastAPI (Python 3.11+) with Pydantic v2 data models.
- **Event Streaming**: Redpanda C++ Kafka-compatible persistent event bus (`telemetry.reflection.feynman.v1`).
- **Evaluation Engine**: LLM Evaluator Node running on vLLM GPU pool producing normalized $\text{PoTI} \in [0.0, 1.0]$.
- **Decay Engine**: Clamped Ebbinghaus-Weibull retention calculator with Jacobi cyclic graph solver.

## 2. API Endpoints
- `POST /api/v1/reflection/feynman/start`: Accepts `StartFeynmanRequest`, returns `StartFeynmanResponse`.
- `POST /api/v1/reflection/feynman/submit`: Accepts `SubmitFeynmanRequest`, evaluates PoTI, applies $\Delta S$, emits telemetry event, returns `SubmitFeynmanResponse`.

## 3. Telemetry Event Specification
- **Event Name**: `timed_feynman_reflection_event`
- **Source Identifier**: `"explicit_timed_feynman"`
- **Required Fields**: `event_id`, `learner_id`, `concept_id`, `target_duration_seconds`, `actual_duration_seconds`, `poti_score`, `poti_breakdown`, `decay_mitigation_factor`, `stability_updated_days`, `retention_updated_m`, `timestamp_utc`.

## 4. Mathematical Guarantees & Non-Functional Requirements
- **Latency SLA**: Evaluation response $T_{\text{eval}} \le 1200\text{ms}$ (P99 $\le 1800\text{ms}$).
- **Division-by-Zero Guard**: Clamping $S \ge 0.10, D \ge 0.50, R \ge 1.00$ to prevent infinite decay rates.
- **Statutory Privacy**: DPDP Act 2023 compliant token anonymization for learners $<18$.
