# Architecture Specification: Timed-Feynman Backend Telemetry & Logic

## 1. System Topology & Data Flow

```
[ PWA Client (Vite) ]
       │
       ├─ (1) POST /api/v1/reflection/feynman/start ──► [ FastAPI Backend ] ──► [ PoTI Prompt Generator ]
       │
       └─ (2) POST /api/v1/reflection/feynman/submit ──► [ FastAPI Backend ]
                                                              │
                                     ┌────────────────────────┴────────────────────────┐
                                     ▼                                                 ▼
                          [ PoTI Evaluator Node ]                           [ Retention Decay Engine ]
                          (Clarity, Simplicity, Analogy, Resolution)        (Computes Delta S & updates M(t))
                                     │                                                 │
                                     └────────────────────────┬────────────────────────┘
                                                              ▼
                                              [ Telemetry Logger (Async Outbox) ]
                                                              │
                                                              ▼
                                            [ Redpanda Bus: telemetry.reflection.feynman.v1 ]
                                            (Event: timed_feynman_reflection_event)
```

## 2. Decoupled Processing Pipeline
1. **Request Ingestion**: Validates Pydantic schemas and client timestamps.
2. **Pedagogical Evaluation**: Evaluator assigns rubric weights ($0.30 C + 0.25 S + 0.25 A + 0.20 R$).
3. **Decay Mitigation Calculation**: Computes duration-scaled half-life boost $\Delta S$.
4. **State Persistence**: Updates learner concept mastery ledger.
5. **Telemetry Dispatch**: Dispatches distinct `timed_feynman_reflection_event` to Redpanda.
6. **Async TEE Proving Gate**: If $\text{PoTI} \ge 0.85$, enqueues asynchronous Stwo M31 proof request in SEV-SNP TEE.
