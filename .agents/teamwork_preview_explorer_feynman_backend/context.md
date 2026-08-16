# Context & Active Decision Log: Timed-Feynman Backend Extension

## Active Decisions
1. **Trigger Separation**: Explicit timed-Feynman mode is learner-initiated and active across flexible duration envelopes (60s, 180s, 300s), distinguishing it from passive ambient 15s pop-quizzes at $M(t) < 0.50$.
2. **Distinct Telemetry Stream**: Telemetry event name `timed_feynman_reflection_event` with `telemetry_source: "explicit_timed_feynman"` published to Redpanda topic `telemetry.reflection.feynman.v1`.
3. **Dynamic Stability Boost**: Half-life stability gain is duration-weighted: $\Delta S = \beta \cdot \text{PoTI} \cdot \sqrt{\min(T_{\text{actual}}, T_{\text{target}})/60.0}$, yielding $+0.35$ to $+0.85$ days stability increase.
4. **Denominator Clamping**: Strict lower bounds on decay denominators ($S \ge 0.10, D \ge 0.50, R \ge 1.00$) to prevent division-by-zero crashes.
5. **Decoupled Architecture**: PoTI is evaluated in Python/vLLM backend layer; ZK STARK proving in TEE is only invoked when $\text{PoTI} \ge 0.85$ for final credentialing.
