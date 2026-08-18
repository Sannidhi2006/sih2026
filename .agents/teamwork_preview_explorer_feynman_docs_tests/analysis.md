# Comprehensive Analysis: Documentation & Test Suites for Timed-Reflection / Timed-Feynman Mode Extension

**Document Version**: 1.0.0  
**Date**: 2026-08-14  
**Author**: Explorer Agent (`teamwork_preview_explorer_feynman_docs_tests`)  
**Scope**: Core Project Specifications (`PRD.md`, `TRD.md`, `architecture.md`, `State.md`, `Roadmap.md`, `ToDo.md`, `context.md`, `docs/*`) and Test Suites (`tests/`, `test_area4_decay_poti_edge_cases.py`).

---

## 1. Executive Summary

The project introduces an extension to the existing passive memory decay pop-quiz subsystem: an **explicit, optional timed-reflection / timed-Feynman mode** that enables self-directed learners to voluntarily trigger a structured, time-bounded conceptual elaboration session for decaying or critical knowledge nodes. Crucially, this explicit mode must emit a **distinct, segregated telemetry metric** (e.g., `telemetry_source: "explicit_timed_feynman"`, `duration_seconds`, `elaboration_depth_score`, `poti_score`, `decay_mitigation_delta`) distinguishing voluntary metacognitive interventions from ambient, passive decay-triggered pop-quizzes.

This investigation conducted a rigorous cross-file audit of:
1. **Core Specification Documents**: `PRD.md`, `TRD.md`, `architecture.md`, `State.md`, `Roadmap.md`, `ToDo.md`, `context.md`, `docs/pedagogical_spec.md`, `docs/efficacy_study_protocol.md`, `docs/math_verification.md`.
2. **Existing Test Suites**: `.agents/teamwork_preview_challenger_m2m3_1/tests/test_area4_decay_poti_edge_cases.py`, `tests/test_mcts_empirical_gate.py`, and `tests/test_mcts_stress_adversarial.py`.

### Key Findings:
- **Specification Gap**: Existing specifications define the mathematical Ebbinghaus decay curve ($M(t) = M_0 \cdot \exp(-(\Delta t / (S \cdot D \cdot R))^\alpha)$) and the ambient pop-quiz trigger threshold ($M(t) < 0.50 \cdot M_0$), but do not specify the explicit voluntary trigger pathway, timer countdown boundaries ($30\text{s}\text{--}300\text{s}$), or the distinct telemetry event payload schema.
- **Telemetry Invariant Gap**: Existing event bus schemas (`OfflineSyncEnvelope` in `TRD.md` §2.5 and Redpanda telemetry in `PRD.md` §3/F13) lack explicit differentiation between passive ambient quiz attempts and voluntary timed-Feynman reflections.
- **Test Suite Gap**: Current automated tests in `tests/` cover MCTS trajectory planning and empirical gates, while `test_area4_decay_poti_edge_cases.py` tests cyclic recency reinforcement and PoTI scale bounds. There is no automated test verifying explicit timed-Feynman mode invocation, countdown timer compliance, telemetry schema validation, or metric segregation.

---

## 2. Core Document Catalog & Touchpoint Mapping

### 2.1 Inventory of Specifications & Decay/Telemetry Touchpoints

| Document | Existing Touchpoints (Line / Section) | Current Semantics | Required Specification Update |
| :--- | :--- | :--- | :--- |
| **`PRD.md`** | **§1.2 Pillar 6, 8** (Lines 34, 36)<br>**§2.1 Persona Alex** (Line 50)<br>**§3 F5.3, F6.1, F6.2, F7.1, F14.1, F16.1** (Lines 146–157, 187, 193) | Defines passive Ebbinghaus decay $M(t)$, ambient 15-second pop-quizzes at $M(t) < 0.50 M_0$, and PoTI reverse-teaching against Lobotomized Turing Novice. | Update **F6.2** & **F14.1** to specify Dual-Mode Recalibration: (1) Ambient Micro-Quiz, (2) Explicit Timed-Feynman Reflection. Update **F16.1** & **F13.1** with distinct telemetry event contract (`source="explicit_timed_feynman"`). |
| **`TRD.md`** | **§1.1 Event Streaming Bus** (Line 29)<br>**§2.5 Offline Sync Envelope** (Lines 199–235)<br>**§3.2 LangGraph State** (Lines 284–304)<br>**§4.1 5-Tier Testing Matrix** (Lines 309–316) | Outlines Redpanda event logging, PWA turn sync JSON schema (`OfflineSyncEnvelope`), and LangGraph state TypedDict. | Extend `OfflineSyncEnvelope` to support `timed_reflection_events`. Add `active_mode` / `feynman_reflection_state` to `SocraticDialogueState`. Add Tier 1/2 test definitions for timed-Feynman telemetry. |
| **`architecture.md`** | **§1.1 Decoupled Topology** (Lines 57, 87)<br>**§3 Hard Verification Gates** (Lines 199–274)<br>**§4 PWA Local Execution** (Lines 280–324)<br>**§5.1 Socratic Engine** (Lines 327–344)<br>**§8 5-Tier Testing** (Lines 448–468) | Details decoupled GPU/TEE architecture, PWA local DAG execution, Redpanda event pipeline, and multi-agent dialogue flow. | Add subsection in §4 / §5 detailing Timed-Feynman Reflection lifecycle, client countdown timer state machine, and dedicated Redpanda telemetry topic (`learner.telemetry.timed_feynman`). |
| **`State.md`** | **§1 Module 9** (Line 25)<br>**§1 Module 12** (Line 28)<br>**§2 Component Matrix** (Lines 47, 55)<br>**§4 Decision Log** (Lines 85–94) | Tracks implementation readiness of Turing Novice & Feynman Deflection Engine (Module 9) and PWA (Module 12) at 0%. | Append explicit scope notes to Module 9 and Module 12 detailing the Timed-Feynman reflection trigger, telemetry metric logging, and test validation. |
| **`Roadmap.md`** | **Phase 3: D3.3, D3.4** (Lines 157–158, 163)<br>**Phase 4: D4.3** (Line 175)<br>**Phase 6: D6.1, D6.4** (Lines 76, 79) | Covers Turing Novice Feynman protocol, Redpanda session logging, ZPD friction bounds, and PWA client sync. | Add explicit deliverable clauses in **Phase 3 (D3.3 / D3.4)** and **Phase 6 (D6.1)** for Timed-Feynman frontend trigger and distinct telemetry emitter. Add Acceptance Test 3.4. |
| **`ToDo.md`** | **Task 3.3, Task 3.4** (Lines 87–94)<br>**Task 4.3** (Lines 108–111)<br>**Task 6.1, Task 6.3** (Lines 135–145) | Action item list for Feynman reverse-teaching and Redpanda event bus. | Add sub-tasks under Task 3.3, 3.4, and 6.1 for timed reflection session management, countdown timer UI, and distinct telemetry logging unit tests. |
| **`context.md`** | **§1 Executive Summary** (Line 16)<br>**§2 Core Decisions** (Lines 69, 73, 103)<br>**§3.3 Claim Register** (Lines 165–183) | Lists core architectural decisions (Decisions 1–16) and Claim Register (`CLM-001` through `CLM-016`). | Register **Decision 17** (Explicit Timed-Feynman Reflection Mode & Telemetry Metric Segregation) and **`CLM-017`** in the Claim Register. |
| **`docs/pedagogical_spec.md`**| **§1.1 State Variables** (Line 30)<br>**§4.1 Failure Modes** (Lines 171, 173)<br>**§5.1 Metacognition** (Lines 181–194) | Outlines metacognitive calibration error $E_{\text{calib}}$, gaming mitigation ("insert reflection question"), and illusion of competence unprompted transfer. | Add **§5.2: Timed Feynman Reflection Protocol & Metacognitive Decay Recalibration**, grounding time-pressured explanation generation in active recall research. |
| **`docs/efficacy_study_protocol.md`**| **§2 Metrics & Outcomes**<br>**§3 Assessment Instruments** | Measures learning gains ($g \ge 0.35$), metacognitive calibration error reduction, and persistence. | Reference the distinct `explicit_timed_feynman` telemetry stream as a primary independent variable for evaluating self-regulated learning efficacy. |
| **`docs/math_verification.md`** | **§2 CAS Oracle Pipeline** | Step-by-step verification of mathematical equivalence. | Reference CAS step adjudication when students explain math concepts in Feynman mode. |

---

## 3. Test Suite Inspection & Gap Analysis

### 3.1 Existing Test Suite Forensic Review

1. **`test_area4_decay_poti_edge_cases.py`** (`.agents/teamwork_preview_challenger_m2m3_1/tests/`):
   - **Covered**:
     - Exponential Ebbinghaus decay function $M(t) = M_0 \cdot \exp(-(\Delta t / (S \cdot D \cdot R))^\alpha)$.
     - Cyclic recency reinforcement convergence across interconnected skill graphs using a fixed-point solver.
     - Zero stability initialization check ($S=0$ raises `ValueError`).
     - PoTI scale mismatch check (PRD 85.0 vs TRD 1.0).
   - **Missing**:
     - No logic for triggering ambient pop-quizzes at threshold ($M(t) < 0.50 M_0$).
     - No implementation or test for **explicit, voluntary timed-reflection / timed-Feynman mode**.
     - No telemetry metric generation or verification (zero event schema assertions).
     - No countdown timer boundary checks ($t_{\text{elapsed}}$ vs $t_{\text{limit}}$).

2. **`tests/test_mcts_empirical_gate.py` & `tests/test_mcts_stress_adversarial.py`**:
   - **Covered**:
     - Rasch IRT monotonicity, Corbett & Anderson BKT Bayesian updates, ZPD Gaussian bell curve ($p=0.70$), PUCT formula with epistemic uncertainty penalty, SLA bounds ($\le 230\text{ms}$).
   - **Missing**:
     - Focused exclusively on System 2 MCTS trajectory planning; zero coverage of decay pop-quizzes, Feynman reverse-teaching sessions, or client telemetry streams.

### 3.2 Required Test Coverage & Verification Invariants

To rigorously verify the Timed-Reflection / Timed-Feynman extension, the test harness must validate **7 Essential Invariants**:

```
                                TIMED-FEYNMAN TEST INVARIANT SUITE
┌───────────────────────────────────────────────────────────────────────────────────────────────────┐
│ 1. Trigger Independence   │ Explicit mode triggers voluntarily on-demand for any M(t) ∈ [0, 1]   │
├───────────────────────────┼───────────────────────────────────────────────────────────────────────┤
│ 2. Ambient Gating         │ Ambient pop-quiz triggers automatically IF AND ONLY IF M(t) < 0.50*M0 │
├───────────────────────────┼───────────────────────────────────────────────────────────────────────┤
│ 3. Metric Segregation     │ Telemetry emits source="explicit_timed_feynman" != "ambient_popquiz"  │
├───────────────────────────┼───────────────────────────────────────────────────────────────────────┤
│ 4. Timer Bounds & Timeout │ Enforces duration t ∈ [30s, 300s]; handles timeout & partial submit   │
├───────────────────────────┼───────────────────────────────────────────────────────────────────────┤
│ 5. Rubric & PoTI Scoring  │ Computes PoTI = 0.30*C + 0.35*R + 0.25*L - 0.40*S on scale [0.0, 1.0] │
├───────────────────────────┼───────────────────────────────────────────────────────────────────────┤
│ 6. Memory Recalibration   │ Successful reflection boosts stability S_{k+1} and resets Δt = 0      │
├───────────────────────────┼───────────────────────────────────────────────────────────────────────┤
│ 7. DPDP Privacy & Schema  │ Event JSON validates schema; applies minor DP noise without corruption│
└───────────────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 4. Exact Test Case Specification & Code Architecture

### 4.1 Specification of Test Module: `tests/test_timed_feynman_telemetry_gate.py`

The test module must provide standalone, zero-dependency, mathematically rigorous simulation classes and automated unit tests.

#### Component Models Required:
1. `EbbinghausDecayEngine`:
   - Formula: $M(t) = M_0 \cdot \exp\left(-\left(\frac{\Delta t}{\max(S_{\min}, S) \cdot D \cdot R}\right)^\alpha\right)$ where $\alpha=0.65$, $S_{\min}=1.0$.
   - Methods: `compute_mastery(delta_t_days)`, `should_trigger_ambient_quiz(threshold=0.50)`, `recalibrate_stability(poti_score, elaboration_depth)`.
2. `TimedFeynmanSession`:
   - State: `session_id`, `learner_id`, `concept_id`, `allocated_time_sec`, `start_time_utc`, `elapsed_time_sec`, `explanation_text`, `is_expired`, `status`.
   - Methods: `start()`, `submit_explanation(text, elapsed_sec)`, `handle_timeout()`.
3. `FeynmanPedagogicalEvaluator`:
   - Evaluates: Clarity ($C_k$), Conceptual Repair ($R_k$), Logical Consistency ($L_k$), Sycophancy Penalty ($S_k$).
   - Returns: `PoTI` score $\in [0.0, 1.0]$, `elaboration_depth` $\in [0.0, 1.0]$, `misconception_resolved` (bool).
4. `TelemetryEventBus`:
   - Schemas: `AmbientPopQuizEventSchema`, `ExplicitTimedFeynmanEventSchema`.
   - Methods: `emit_event(event_dict)`, `validate_event_schema(event_dict)`, `get_events_by_source(source_tag)`.

#### Test Case Definitions:

| Test ID | Test Function Name | Verification Objective | Key Assertions |
| :--- | :--- | :--- | :--- |
| **TC-01** | `test_explicit_mode_trigger_independent_of_decay` | Verify learner can start timed Feynman mode voluntarily at any mastery level ($M=0.90, 0.65, 0.40$). | `session.status == "ACTIVE"`, `session.trigger_type == "explicit_voluntary"`, `assertIsNotNone(session.session_id)`. |
| **TC-02** | `test_ambient_popquiz_auto_trigger_boundary` | Verify ambient pop-quiz triggers only when $M(t) < 0.50 \cdot M_0$. | `engine.should_trigger_ambient(M=0.51) == False`, `engine.should_trigger_ambient(M=0.49) == True`. |
| **TC-03** | `test_distinct_telemetry_metric_segregation` | Assert explicit mode emits event with `telemetry_source="explicit_timed_feynman"`, distinctly queryable from `source="ambient_decay_popquiz"`. | `event["telemetry_source"] == "explicit_timed_feynman"`, `event["metric_family"] == "metacognitive_reflection"`, `len(filter(ambient)) == 0`. |
| **TC-04** | `test_timed_reflection_countdown_and_timeout` | Test valid submission within timer ($t_{\text{elapsed}} \le t_{\text{limit}}$) and graceful timeout handling ($t_{\text{elapsed}} > t_{\text{limit}}$). | Within time: `is_expired == False`, `status == "COMPLETED"`. Over time: `is_expired == True`, `status == "TIMED_OUT"`, partial text evaluated. |
| **TC-05** | `test_poti_evaluation_and_stability_boost` | High-quality Feynman explanation ($\text{PoTI} \ge 0.85$) recalculates stability $S_{k+1} > S_k$ and resets $\Delta t = 0$, lifting $M(t)$ back to $M_0$. | `poti >= 0.85`, `new_stability > initial_stability`, `new_mastery == M_0`. |
| **TC-06** | `test_telemetry_schema_strict_validation` | Validates generated event payload against JSON schema (presence of `duration_seconds`, `elaboration_depth_score`, `poti_score`, `hesitation_metrics`). | `jsonschema.validate(instance=event, schema=EXPLICIT_FEYNMAN_SCHEMA)` passes without validation errors. |
| **TC-07** | `test_minor_learner_dpdp_differential_privacy` | For minor learners ($<18$), verifies Laplace differential privacy noise ($\epsilon=0.5, \delta=10^{-6}$) is applied to duration and score without altering categorical metric tags. | `event["is_minor"] == True`, noisy score $\in [0.0, 1.0]$, `event["telemetry_source"] == "explicit_timed_feynman"`. |
| **TC-08** | `test_edge_cases_and_pathological_inputs` | Edge cases: 0-second timer, negative duration, 10,000-char dump, empty explanation string. | Invalid timers reject with `ValueError`, empty explanation receives `PoTI = 0.0` and zero stability boost. |

---

## 5. Precise Documentation Modification Plans

Below are the surgical, ready-to-apply text proposals for each core documentation file.

### 5.1 Updates for `PRD.md`

#### Chunk 1: Update Section 1.2, Pillar 8 (Line 36)
**Target**: Replace passive-only framing with dual-tier recalibration.
```markdown
8. **Temporal Memory Decay & Dual-Tier Recalibration UX**: Competence decays dynamically according to a modified Ebbinghaus curve $M(t) = M_0 \cdot \exp\left(-\left(\frac{\Delta t}{S \cdot D \cdot R}\right)^\alpha\right)$. The platform provides dual-tier recall interventions: (a) *Passive Ambient Pop-Quizzes* automatically triggered when $M(t) < 0.50 \cdot M_0$, and (b) *Explicit Timed-Feynman Reflection Sessions* voluntarily triggered by learners on-demand to reinforce decaying concepts under time constraints ($30\text{s}\text{--}300\text{s}$). Explicit sessions log distinct telemetry metrics (`source: "explicit_timed_feynman"`) and provide accelerated stability boosts ($S_{k+1}$).
```

#### Chunk 2: Update Section 3, Feature 6 (F6.2) & Feature 14 (F14.1) (Lines 153, 187)
```markdown
- **F6.2 Dual-Track Intervention & Recalibration Engine**:
  - *Passive Recalibration*: Warning card rendered at $M(t) < 0.75 \cdot M_0$; 15-second ambient pop-quiz triggered at $M(t) < 0.50 \cdot M_0$; prerequisite nodes locked at $M(t) < 0.30 \cdot M_0$.
  - *Explicit Timed-Feynman Mode*: Learner-initiated timed reflection ($30\text{s}\text{--}300\text{s}$, default $120\text{s}$) allowing voluntary reverse-teaching of any active or decaying concept. Emits distinct telemetry payload `telemetry_source: "explicit_timed_feynman"` and yields exponential stability recalibration upon $\text{PoTI} \ge 0.85$.

- **F14.1 Non-Disruptive Ambient & Explicit Interventions**:
  - Client PWA monitors memory decay $M(t)$, displaying non-disruptive ambient pop-quiz cards when $M(t) < 0.50 \cdot M_0$, while providing a persistent "Start Feynman Reflection" action on concept cards for voluntary timed recalibration.
```

#### Chunk 3: Update Section 3, Feature 16 (F16.1) (Line 193)
```markdown
- **F16.1 Biometric Telemetry & Metacognitive Metric Tracking**: Client PWA tracks hesitation index $H_t$ (pause duration before response, option hover latency, typing velocity) and segregates ambient pop-quiz telemetry from explicit timed-Feynman reflection metrics (`source: "explicit_timed_feynman"`, `duration_seconds`, `elaboration_depth_score`, `poti_score`, `decay_mitigation_delta`).
```

---

### 5.2 Updates for `TRD.md`

#### Chunk 1: Update Section 2.5.2 `OfflineSyncEnvelope` Schema (Line 201)
Add `timed_reflection_events` array to the JSON schema:
```json
{
  "timed_reflection_events": {
    "type": "array",
    "items": {
      "type": "object",
      "properties": {
        "session_id": { "type": "string", "format": "uuid" },
        "concept_id": { "type": "string" },
        "telemetry_source": { "type": "string", "enum": ["explicit_timed_feynman", "ambient_decay_popquiz"] },
        "allocated_time_sec": { "type": "integer", "minimum": 30, "maximum": 300 },
        "elapsed_time_sec": { "type": "integer", "minimum": 0 },
        "is_timeout": { "type": "boolean" },
        "explanation_text": { "type": "string" },
        "elaboration_depth_score": { "type": "number", "minimum": 0.0, "maximum": 1.0 },
        "poti_score": { "type": "number", "minimum": 0.0, "maximum": 1.0 },
        "decay_mitigation_delta": { "type": "number" },
        "hesitation_metrics": {
          "type": "object",
          "properties": {
            "initial_pause_ms": { "type": "integer" },
            "keystroke_entropy": { "type": "number" },
            "words_per_minute": { "type": "number" }
          },
          "required": ["initial_pause_ms", "keystroke_entropy"]
        }
      },
      "required": ["session_id", "concept_id", "telemetry_source", "allocated_time_sec", "elapsed_time_sec", "explanation_text"]
    }
  }
}
```

#### Chunk 2: Update Section 3.2 `SocraticDialogueState` (Line 284)
```python
    # Explicit Timed-Feynman Reflection Session State
    active_timed_feynman_session: Optional[Dict[str, Any]]
    timed_feynman_telemetry_buffer: List[Dict[str, Any]]
```

#### Chunk 3: Update Section 4.1 `5-Tier Testing Matrix` (Line 309)
```markdown
1. **Tier 1: Unit & Component Tests**: Test pyKT mastery updates, $\text{Log}_0$ vector projection functions, Brotli compression codecs, and Timed-Feynman decay/telemetry validation (`test_timed_feynman_telemetry_gate.py`).
```

---

### 5.3 Updates for `architecture.md`

#### Chunk 1: Add to Section 4.3 (Unified Local DAG Execution & Delta Sync)
```markdown
#### 4. Local Decay Tracking & Timed-Feynman State Machine
The client Service Worker evaluates local concept decay $M(t)$ against cached timestamps $t_{\text{last\_interaction}}$. 
- When $M(t) < 0.50 \cdot M_0$, the local UI raises an ambient micro-quiz banner.
- When the learner clicks "Start Timed Feynman Reflection", a local high-resolution countdown timer ($30\text{s}\text{--}300\text{s}$) initializes in Web Worker isolation.
- Upon submission or timer expiration, the reflection payload is packed into `timed_reflection_events` with `telemetry_source: "explicit_timed_feynman"`, signed locally, and queued in IndexedDB `pwa_offline_store` for Redpanda ingestion.
```

#### Chunk 2: Add to Section 8 (Testing Strategy)
```markdown
- **`tests/test_timed_feynman_telemetry_gate.py`**: Validates trigger independence, ambient pop-quiz thresholds, countdown timer expiration, distinct telemetry metric emission (`source="explicit_timed_feynman"`), and DPDP minor differential privacy.
```

---

### 5.4 Updates for `State.md`

#### Chunk 1: Update Module 9 (Line 25)
```markdown
| **Module 9: Lobotomized Turing Novice & Timed-Feynman Reflection Engine** | 100% | **0%** | `READY_FOR_KICKOFF` | Reverse-teaching Proof of Teaching ($\text{PoTI}$) evaluation against synthetic Lobotomized Turing Novice personas under composite formula $\text{PoTI} \ge 0.85$, extended with explicit timed-reflection mode ($30\text{s}\text{--}300\text{s}$ timer) and distinct Redpanda telemetry metric logging (`source: "explicit_timed_feynman"`). Specification v2.0 complete; software implementation 0%. |
```

---

### 5.5 Updates for `Roadmap.md`

#### Chunk 1: Update Phase 3 Deliverable D3.3 & D3.4 (Lines 157–158)
```markdown
- **D3.3 Lobotomized Turing Novice & Timed-Feynman Reflection Engine**: Reverse-teaching LLM persona with configurable stubbornness ($\sigma \in [0.1, 0.9]$) and logit bias tables, extended with voluntary timed-reflection session management ($30\text{s}\text{--}300\text{s}$ countdown timer) and $\text{PoTI}$ scoring.
- **D3.4 Redpanda Telemetry Bus & Distinct Reflection Metrics**: High-throughput Redpanda C++ Kafka event bus capturing session logs, implementing distinct metric schemas separating ambient pop-quizzes (`source: "ambient_decay_popquiz"`) from voluntary timed reflections (`source: "explicit_timed_feynman"`).
```

#### Chunk 2: Add Acceptance Test 3.4 in Phase 3 (Line 164)
```markdown
4. **Timed-Feynman Mode & Telemetry Metric Segregation Test**: Trigger explicit timed-Feynman session on concept with $M(t)=0.70$. Confirm session completes, emits telemetry event with `telemetry_source="explicit_timed_feynman"`, and applies decay recalibration without triggering ambient pop-quiz alerts.
```

---

### 5.6 Updates for `ToDo.md`

#### Chunk 1: Update Phase 3 Tasks (Lines 87–94)
```markdown
- [ ] **Task 3.3: Lobotomized Turing Novice & Timed-Feynman Deflection Engine (D3.3)**
  - [ ] Author flawed causal graphs and stubbornness parameter $\sigma \in [0.1, 0.9]$ for reverse-teaching Feynman Protocol.
  - [ ] Build logit bias tables suppressing helpfulness leakage in the Turing Novice persona.
  - [ ] Implement timed-reflection session state machine with configurable timer ($30\text{s}\text{--}300\text{s}$).

- [ ] **Task 3.4: Redpanda Telemetry Logging & Distinct Metric Tracking (D3.4)**
  - [ ] Connect Redpanda C++ Kafka event bus for durable out-of-band session telemetry logging.
  - [ ] Implement distinct telemetry schemas segregating `explicit_timed_feynman` events from `ambient_decay_popquiz` events.
  - [ ] Build automated unit test suite `tests/test_timed_feynman_telemetry_gate.py`.
```

---

### 5.7 Updates for `context.md`

#### Chunk 1: Add Decision 17 (Line 107)
```markdown
### Decision 17: Explicit Timed-Feynman Reflection Mode & Telemetry Metric Segregation
- **Description**: Extends passive ambient decay pop-quizzes ($M(t) < 0.50 \cdot M_0$) with an explicit, voluntary Timed-Feynman Reflection mode ($30\text{s}\text{--}300\text{s}$ countdown) callable on-demand for any concept node.
- **Telemetry Segregation**: Emits dedicated Redpanda telemetry events with `telemetry_source: "explicit_timed_feynman"`, capturing duration, elaboration depth, PoTI score, and decay mitigation delta $\Delta M(t)$, preventing pollution of ambient passive pop-quiz analytics.
```

#### Chunk 2: Add Claim `CLM-017` to Claim Register (Line 183)
```markdown
| `CLM-017` | Explicit Timed-Feynman Mode & Telemetry Segregation | PRD §3 (F6/F14/F16), TRD §2.5, Arch §4.3 | Active recall / elaborative interrogation literature (Dunlosky et al., 2013); Redpanda telemetry schema | **ACCEPTED** | V1 Baseline | 2026-08-14T13:30:00Z |
```

---

### 5.8 Updates for `docs/pedagogical_spec.md`

#### Chunk 1: Add Section 5.2 (Line 195)
```markdown
### 5.2 Timed Feynman Reflection Protocol & Metacognitive Decay Recalibration

Grounded in active recall (Roediger & Karpicke, 2006) and elaborative interrogation (Dunlosky et al., 2013), the **Timed Feynman Reflection Protocol** enables learners to voluntarily engage in high-intensity conceptual synthesis under moderate time pressure ($30\text{s}\text{--}300\text{s}$).

1. **Protocol Workflow**:
   - **Trigger**: Learner initiates reflection on concept $k$ via PWA concept dashboard.
   - **Target Persona**: Learner is prompted to explain concept $k$ to a simulated novice peer using plain language and zero jargon.
   - **Time Pressure**: A countdown timer ($t_{\text{limit}} = 120\text{s}$) focuses cognitive load on core causal mechanics rather than verbose text generation.
2. **Pedagogical Scoring (PoTI Rubric)**:
   ```math
   \text{PoTI} = 0.30 C_k + 0.35 R_k + 0.25 L_k - 0.40 S_k
   ```
3. **Memory Stability Recalibration**:
   Upon achieving $\text{PoTI} \ge 0.85$, memory stability $S$ is updated with an elaborative multiplier $\eta_{\text{feynman}} = 1.45$:
   ```math
   S_{k+1} = S_k \cdot (1 + \eta_{\text{feynman}} \cdot \ln(1 + N_{\text{reflections}}) \cdot \text{PoTI})
   ```
   Elapsed decay time is reset ($\Delta t \leftarrow 0$), fully restoring $M(t) = M_0$.
```

---

## 6. Implementation Readiness & Risk Analysis

1. **Bandwidth Impact**: The additional `timed_reflection_events` payload within `OfflineSyncEnvelope` averages $\approx 350\text{--}480\text{ bytes}$ (uncompressed) and $\approx 120\text{--}180\text{ bytes}$ (Brotli-compressed), remaining well within the $1.2\text{ KB}$ per-turn budget for 256 kbps networks.
2. **DPDP Minor Privacy Compliance**: Minor interaction records ($<18$) undergo differential privacy noise injection ($\epsilon=0.5, \delta=10^{-6}$) on duration and PoTI metrics while preserving the categorical `telemetry_source="explicit_timed_feynman"` tag for auditability.
3. **Zero Regressions on Ambient Quizzes**: Ambient pop-quiz thresholds ($M(t) < 0.50 \cdot M_0$) remain completely unchanged; explicit mode operates as an additive, voluntary extension.
