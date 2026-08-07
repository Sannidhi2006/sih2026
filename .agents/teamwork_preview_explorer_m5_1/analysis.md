# Pedagogical Engine Specification (§§7–12) Integration Blueprint

# Project Title: Self-Sovereign Socratic Engine & Human Capital Economic Protocol

**Document Version**: 1.0.0  
**Author**: Explorer Subagent (`teamwork_preview_explorer_m5_1`)  
**Target Project Directory**: `c:\Users\Vinyas G M\OneDrive\Desktop\SIH`  
**Status**: Comprehensive Integration Analysis & Blueprint Complete  
**Date**: 2026-08-06  

---

## Executive Summary & Scope Overview

This blueprint provides the definitive, line-by-line integration plan for incorporating the **Pedagogical Engine Specification (§§7–12)** into the existing 6-document architecture suite (`architecture.md`, `TRD.md`, `PRD.md`, `Roadmap.md`, `State.md`, `context.md`) located at `c:\Users\Vinyas G M\OneDrive\Desktop\SIH`.

The pedagogical engine specification bridges private cognitive evaluation and verified credentialing by defining the mechanisms that generate the signal worth certifying. Every new component plugs directly into existing named entities (**System 1 Socratic Tutor**, **System 2 Director RL Agent**, **Red Team Adversary Agent**, **Neo4j Hybrid Graph-Vector DB**, **GCP Confidential Space Enclave**, **Cairo 1.0 zk-STARK Prover**, **PoTI**, **Socratic Score**, **Epistemic RAG**, **Micro-Friction UX**) without introducing parallel or redundant systems.

### Version Increment Matrix

| Target Document | Current Version | Target Version | Scope of Integration |
| :--- | :--- | :--- | :--- |
| `architecture.md` | `1.2.0` | `1.3.0` | Addition of H3 subsections `### 7.` through `### 12.` under `## Dedicated Subsystem Specifications`, updating diagrams, technology stack table, and adding References [1]–[11]. |
| `TRD.md` | `1.2.0` | `1.3.0` | Neo4j `:Misconception` graph schema, extended `LearnerPOMDPState` vector, Beta update rules, cold-start Poincaré prior algorithm, reward formula $R$ contract, model-independence routing interface, ZPD friction $\phi$ calculation, notification scheduler engine rules, and out-of-enclave anonymized analytics schema. |
| `PRD.md` | `1.2.0` | `1.3.0` | Addition of Product Features F8 through F13, persona mappings (Alex, Elena, Dr. Marcus, Sophia), system SLAs, KPIs, and experiment design criteria. |
| `Roadmap.md` | `1.1.0` | `1.2.0` | Phased implementation plan (Phases 6 & 7 or extended Phases 2–5), explicit 3-layer KT phasing (Layers a+c in early phase, Layer b deferred to post-transcript volume phase), deliverable labels `D<Phase>.<N>`, and acceptance tests. |
| `State.md` | `1.2.0` | `1.3.0` | Addition of 6 new subsystem entries in System Readiness Index (SRI) and Architectural Component Readiness Matrix at `SPEC_COMPLETE` / `NOT_IMPLEMENTED` status. |
| `context.md` | `1.2.0` | `1.3.0` | Addition of 4 mandatory architectural boundaries (Model Independence §8.4, Reward Metric Blocklist §8.2, Notification Scheduling Rule §9.2, Anonymized Analytics Gap §11.4) and Project File Artifact Index update. |

---

## 1. `architecture.md` Integration Blueprint (R1, R7, R8)

### 1.1 Placement & Heading Hierarchy
- **Parent Section**: `## Dedicated Subsystem Specifications` (starts at line 62 in existing `architecture.md`).
- **Insertion Location**: Immediately after `### 6. Cryptographic Half-Life & Temporal Decay System` (lines 262–281) and before `## Abstract Logical Data Flows` (line 284).
- **Subsections to Add**:
  - `### 7. Learner Model Architecture (Dialogue-Native Hybrid Knowledge Tracing & Poincaré Prior)`
  - `### 8. Multi-Stage RL & Un-Gameable Reward Engine Architecture`
  - `### 9. Desirable Difficulty & ZPD Grounding Architecture`
  - `### 10. Multi-Layer Failure-Mode Analysis & Guardrail Matrix`
  - `### 11. Evaluation Metrics & Anonymized Analytics Infrastructure`
  - `### 12. Metacognition & Micro-Teaching Architecture`
  - `### 13. References & Academic Citations` (or integrated at H2 level before footer)

### 1.2 Detailed Content Specifications for `architecture.md`

#### Subsection 7: Learner Model Architecture
- **7.1 Chosen Architecture: Dialogue-Native Hybrid Knowledge Tracing**:
  - Contrast classical BKT (discrete right/wrong assumptions) with open Socratic dialogue where reasoning contains the primary signal.
  - Detail three layers:
    - **(a) Structured layer**: Skill and misconception nodes live in existing Neo4j store (§3). Skill nodes carry Beta($\alpha, \beta$) mastery distributions.
    - **(b) Latent dialogue layer**: Knowledge-tracing head consuming exchange text, grounded in Next Token Knowledge Tracing (LLM representations of learner history and exchange content outperforming prior SOTA KT models [1]).
    - **(c) Cold-start layer**: Seeding initial mastery prior from LLM-based estimate of relationship to calibrated neighbors [2][3]. Use Poincaré distance $d_{\mathbb{B}}$ computed by ontology engine (§3) as confidence weight on prior.
  - **Extended State Vector (Extends POMDP state in §1)**:
    $$S_t = [ \mathbf{v}_{\text{mastery}}, \mathbf{v}_{\text{misconception}}, \text{ErrorRate}_t, \text{Latency}_t, \text{Hesitation}_t, \text{Calibration}_t, \mathbf{v}_{\text{motivation}} ]$$
    - Explicitly detail extension from §1 state vector $S_t = [\mathbf{v}_{\text{mastery}}, \text{ErrorRate}_t, \text{Latency}_t, \text{Hesitation}_t]$:
      - $\mathbf{v}_{\text{mastery}}$: Vector of $\text{Beta}(\alpha, \beta)$ pairs per active skill node (not scalar).
      - $\mathbf{v}_{\text{misconception}}$: Sparse vector over misconception-node IDs flagged by Red Team Agent (§7.2).
      - $\text{Calibration}_t$: Running confidence–accuracy correlation (feeds §12).
      - $\mathbf{v}_{\text{motivation}}$: Free-text embedding refreshed via explicit check-ins (§7.4).
- **7.2 Misconception Map — Graph Schema**:
  - Neo4j node label `:Misconception {description, surface_or_structural: bool, first_observed, confidence}`.
  - Edge `(:Learner)-[:EXHIBITS_MISCONCEPTION {confidence, decay_rate}]->(:Misconception)`.
  - Edge `(:Misconception)-[:BLOCKS]->(:Skill)` for Director distance queries.
  - Populated out-of-band by Red Team Agent critique, gated by Epistemic RAG (§4) citation trace.
- **7.3 Uncertainty Representation & Diagnostic Loop**:
  - Graded-positive increments $\alpha$ by confidence weight $w$; graded-negative increments $\beta$. Discount $w$ when signal is single-model pass (§8.4, §10).
  - Diagnostic loop trigger: 95% credible interval width $> 0.3$ on active skill node OR 15 interactions. Log prediction error as `learner_model_fidelity` metric (§11).
- **7.4 Motivation / Aspiration Profile**:
  - Light-weight free-text embedding, refreshed via occasional explicit optional check-in questions from Tutor Agent.
- **7.5 Trust Boundary & Enclave Isolation**:
  - Enclave-resident state extending §2 boundary. Only thresholded boolean claims leave enclave to Skill Vault.
- **Marked Callout (R8 - Open Question)**:
  > **Open Question (§7.5)**: The three-layer hybrid adds real engineering surface area versus a single-method approach. If Phase 1 is single-domain, consider shipping with just (a) and (c) — structured Beta-tracking plus LLM-seeded cold start — and adding (b), the dialogue-native latent layer, once there's enough real transcript volume to train it against transfer outcomes rather than the immediate metrics it would otherwise be tuned on.

#### Subsection 8: Multi-Stage RL & Un-Gameable Reward Engine Architecture
- **8.1 What the Director Actually Optimizes**:
  - Evaluated at end of skill-node attempt:
    $$R = w_1 \cdot \Delta\text{Mastery}_{\text{delayed}} + w_2 \cdot \text{Transfer\_score} + w_3 \cdot \text{Retention}_{\text{28d}} + w_4 \cdot \Delta\text{Calibration} - w_5 \cdot \text{Hint\_Dependency} - \lambda \cdot \text{KL}(\pi \parallel \pi_{\text{SFT}})$$
  - Detail all 6 components and KL anchor safeguard [4].
- **8.2 Explicit Blocklist — Never a Direct Reward Term**:
  - Blocklisted metrics: Time-on-platform, session frequency or streak length, raw message count, in-the-moment self-reported satisfaction, content-completion percentage, notification click-through.
  - Hard rule: Never appear as $w_i$ term in $R$, even at near-zero weight.
- **8.3 Training Path (Director Origin)**:
  1. Bootstrap (pre-launch): Supervised imitation from expert tutors (Director v0).
  2. Early production: Contextual bandits over pre-approved action set.
  3. Maturity: Offline RL / preference optimization (DPO/GRPO) with learned reward model [4][5].
  4. Frontier: Hierarchical RL.
- **8.4 Reward/Grading Model Independence**:
  - Load-bearing safety rule: Grading model computing Socratic Score (feeding ZK circuit & reward) MUST NOT share weights or model family with Tutor Agent or Red Team Agent [9].
- **8.5 Relationship to PoTI**:
  - PoTI (§5) is one input into `Transfer_score` for teaching-credential pathway, not a separate reward signal.
- **Marked Callout (R8 - Open Question)**:
  > **Open Question (§8.5)**: The weights $w_1 \dots w_5$ above are a starting structure, not tuned values — they need real trajectory data. Treat the shape of the formula (delayed, transfer-weighted, calibration-aware, hint-penalized, KL-anchored) as the actual specification; the weights are a Phase 2 calibration exercise.

#### Subsection 9: Desirable Difficulty & ZPD Grounding Architecture
- **9.1 Grounding $\phi$ in Measurable Success Rate**:
  - $P(\text{correct}) = \sigma(\text{mastery\_estimate} - \text{item\_difficulty})$, using Beta-mean of $\mathbf{v}_{\text{mastery}}$ entry.
  - $\phi = 1 - P(\text{correct})$. Target band $\phi \in [0.45, 0.65]$ corresponds to 35–55% miss rate.
- **9.2 Hard Rule: Micro-Friction UX Rule Engine**:
  - GFM Table: Triggers, Basis, Allowed status.
  - Notification scheduler rule: Must take skill-decay state as input; MUST NOT take session-absence duration as an independent input.
- **9.3 ZPD Targeting via Upper Bound**:
  - Target difficulty locus set to upper bound of 95% credible interval ("just beyond confirmed ability frontier").

#### Subsection 10: Multi-Layer Failure-Mode Analysis & Guardrail Matrix
- Include complete 8-row GFM Pipe Table:
  1. Reward hacking (Offline audit vs delayed transfer -> Freeze policy & rollback -> Escalates to Human Oracle).
  2. Hallucinated / over-generous grading [7] (Independent grading model §8.4 cross-check -> Flag divergent grades & withhold ZK proof -> Escalates to Blinded K=3 SME).
  3. Sycophantic scoring [8][9] (Adversarial rebuttal injection -> Discount confidence weight $w$ -> Escalates to SME review).
  4. Turing Novice invalidity (Simulated error vs real misconception graph -> Re-tune persona & suspend PoTI -> Escalates to Human Oracle).
  5. Fake personalization (Diversity check -> Flag Tutor prompt template).
  6. Challenge miscalibration (Realized success rate vs target $\phi$ -> Auto-revert Director checkpoint).
  7. Dependency on hints (`Hint_Dependency` term trending up -> Action-space penalty & surface to learner).
  8. Hidden curriculum collapse (Coverage audit -> Rebalance curriculum planner).

#### Subsection 11: Evaluation Metrics & Anonymized Analytics Infrastructure
- **11.1 Primary Metrics**: Delayed post-test, 28-day retention, transfer score, skill velocity, misconception reduction rate.
- **11.2 Secondary Metrics**: Calibration quality, personalization quality, learner trust direct survey, metacognition trend.
- **11.3 Proxy / Vanity Metrics**: Monitor only, never optimize (session frequency, session duration, streak length, etc.).
- **11.4 Instrumentation Gap**: Anonymized Analytics Layer sitting outside per-user trust boundary (§2) to compute aggregate metrics.
- **11.5 Experiment Design**: Learner-level randomization, min 2 weeks learning gain, 8 weeks retention, $N \ge 200$ per arm.

#### Subsection 12: Metacognition & Micro-Teaching Architecture
- **12.1 Two-Tier Design**:
  - Tier 1: Retrieval-Teaching Micro-Loop (routine, un-credentialed Socratic practice, feeds misconception map §7.2 and $\text{Calibration}_t$ §7.3).
  - Tier 2: Full Feynman Protocol / Turing Novice (§5, credentialing exam moment).
- **12.2 Learning-by-Teaching Literature Constraints**:
  1. Scaffold how to teach, not what the answer is [10].
  2. Prefer delivering an explanation over merely preparing one [11].
- **12.3 Metacognitive Calibration**: $\text{Calibration}_t$ tracking, surfacing persistent miscalibration to learner.
- **12.4 Grounding in SOTA**: Aligns with Google LearnLM explicit plan/monitor/reflect prompting [4].

#### Academic Citations / References Section
- Preserve citations [1]–[11] in full markdown formatting at the end of the section.

---

## 2. `TRD.md` Technical Contracts & Schemas Blueprint (R2, R7)

### 2.1 Component Specifications & Schemas to Add

#### 1. Extended LangGraph State Vector (`TRD.md` §2.2)
Modify `LearnerPOMDPState` Python TypedDict to include the full §7.1 state vector:
```python
class BetaMasteryPair(TypedDict):
    alpha: float
    beta: float

class LearnerPOMDPState(TypedDict):
    mastery_vector: Dict[str, BetaMasteryPair]  # Skill Node ID -> Beta(α, β) distribution
    misconception_vector: List[str]              # Active exhibited misconception node IDs
    error_rate: float
    response_latency_ms: int
    hesitation_index: float
    calibration_index: float                     # Running confidence-accuracy correlation
    motivation_embedding: List[float]            # 3072D free-text aspiration embedding
```

#### 2. Neo4j Misconception Graph Schema (`TRD.md` §4.3)
```cypher
// Cypher Schema for Misconception Graph Mapping
CREATE CONSTRAINT misconception_id_unique IF NOT EXISTS
FOR (m:Misconception) REQUIRE m.id IS UNIQUE;

// Node Label Schema:
// (:Misconception { id: STRING, description: STRING, surface_or_structural: BOOLEAN, first_observed: DATETIME, confidence: FLOAT })

// Edge Schemas:
// (:Learner)-[:EXHIBITS_MISCONCEPTION { confidence: FLOAT, decay_rate: FLOAT, last_observed: DATETIME }]->(:Misconception)
// (:Misconception)-[:BLOCKS { severity: FLOAT }]->(:SkillNode)
```

#### 3. Cold-Start Poincaré Prior Seeding Algorithm (`TRD.md` §3.3)
```python
def calculate_cold_start_prior(new_node_id: str, nearest_neighbors: List[Tuple[str, float]]) -> BetaMasteryPair:
    """
    Computes Beta prior (alpha_0, beta_0) for a cold-start skill node based on 
    Poincaré distance-weighted confidence from calibrated neighbor nodes.
    """
    weighted_alpha_sum = 0.0
    weighted_beta_sum = 0.0
    total_weight = 0.0
    
    for neighbor_id, d_B in nearest_neighbors:
        # Confidence weight derived from hyperbolic Poincaré distance
        w_i = math.exp(-d_B)
        neighbor_beta = get_calibrated_beta(neighbor_id)
        weighted_alpha_sum += w_i * neighbor_beta.alpha
        weighted_beta_sum += w_i * neighbor_beta.beta
        total_weight += w_i
        
    alpha_prior = max(1.0, weighted_alpha_sum / total_weight)
    beta_prior = max(1.0, weighted_beta_sum / total_weight)
    return BetaMasteryPair(alpha=alpha_prior, beta=beta_prior)
```

#### 4. Director Multi-Stage RL Reward Function & Blocklist Rule Contract (`TRD.md` §3.4)
```python
class RewardFunctionCalculator:
    def __init__(self, w1: float, w2: float, w3: float, w4: float, w5: float, lambda_kl: float):
        self.w1 = w1  # Delayed mastery weight
        self.w2 = w2  # Transfer score weight
        self.w3 = w3  # 28d retention weight
        self.w4 = w4  # Calibration delta weight
        self.w5 = w5  # Hint dependency penalty weight
        self.lambda_kl = lambda_kl  # KL divergence penalty anchor

    def compute_reward(
        self,
        delta_mastery_delayed: float,
        transfer_score: float,
        retention_28d: float,
        delta_calibration: float,
        hint_dependency: float,
        kl_divergence: float,
        telemetry_metadata: Dict[str, Any]
    ) -> float:
        # Enforcement of Section 8.2 Blocklist Rule
        BLOCKLISTED_KEYS = {"session_frequency", "streak_length", "message_count", "in_moment_satisfaction", "completion_pct", "notification_clicks"}
        for key in BLOCKLISTED_KEYS:
            if key in telemetry_metadata and telemetry_metadata[key] is not None:
                raise ValueError(f"Blocklisted metric '{key}' detected in reward computation pipeline!")

        R = (
            self.w1 * delta_mastery_delayed +
            self.w2 * transfer_score +
            self.w3 * retention_28d +
            self.w4 * delta_calibration -
            self.w5 * hint_dependency -
            self.lambda_kl * kl_divergence
        )
        return R
```

#### 5. Model-Independence Dual-Family Grading Router (`TRD.md` §2.4)
Define interface ensuring Tutor Agent (e.g., Anthropic Claude / Llama-3) and Socratic Score Evaluator (e.g., OpenAI GPT-4o / DeepSeek) utilize completely distinct model providers and API key configurations to satisfy §8.4 and §10 sycophancy constraints.

#### 6. Micro-Friction UX Notification Scheduler Rule Engine (`TRD.md` §2.5)
```python
def schedule_skill_refresh_notification(
    learner_id: str,
    skill_decay_states: Dict[str, float],
    session_absence_days: float  # MUST NOT be used independently
) -> Optional[NotificationTask]:
    """
    Hard Rule (§9.2): Notification scheduler takes skill-decay state M(t) as input
    and MUST NOT take session-absence duration as an independent gating input.
    """
    FORGETTING_THRESHOLD = 0.50  # Critical decay threshold
    
    decayed_skills = [
        skill_id for skill_id, M_t in skill_decay_states.items()
        if M_t < FORGETTING_THRESHOLD
    ]
    
    if not decayed_skills:
        return None  # No notification triggered based solely on session absence days!
        
    target_skill = min(decayed_skills, key=lambda k: skill_decay_states[k])
    return NotificationTask(learner_id=learner_id, target_skill=target_skill, type="MICRO_REFRESHER")
```

#### 7. Out-of-Enclave Anonymized Analytics Schema (`TRD.md` §4.4)
JSON schema for aggregate longitudinal metric collection (`anonymized_analytics_schema.json`) detailing cohort-level delayed post-test results, 28-day retention metrics, and learner-level randomized experiment tracking without compromising enclave trust boundaries (§11.4).

---

## 3. `PRD.md` Product Feature & Persona Blueprint (R3, R7)

### 3.1 New Product Features (F8 – F13)

- **Feature 8 (F8): Dialogue-Native Hybrid Knowledge Tracing & Misconception Mapping**:
  - 3-layer KT combining Neo4j Beta mastery distributions, LLM latent dialogue representations, and Poincaré cold-start prior estimates.
  - Automated misconception extraction from Red Team critiques into Neo4j `:Misconception` graph nodes.
  - Low-stakes diagnostic probes triggered upon credible interval width $>0.3$ or 15 turns.
- **Feature 9 (F9): Multi-Stage RL & Un-Gameable Reward Engine**:
  - Director optimization driven by delayed post-tests, transfer performance, 28-day retention, metacognitive calibration, and KL policy anchors.
  - Strict exclusion of vanity metrics (streaks, session length, completion rates) from reward terms.
  - 4-stage progression: Supervised imitation -> Contextual bandits -> Offline preference optimization (DPO/GRPO) -> Hierarchical RL.
- **Feature 10 (F10): ZPD Grounding & Friction Calibration**:
  - Grounding target cognitive friction $\phi \in [0.45, 0.65]$ in a 35–55% miss rate ($1 - P(\text{correct})$).
  - Upper-bound credible interval targeting for ZPD locus ("just beyond confirmed ability").
  - Hard constraint on notification engine blocking streak-based push notifications.
- **Feature 11 (F11): Multi-Layer Failure Guardrails & Model Independence**:
  - 8-class failure mode matrix with automated detection, system response, and escalation paths (Human Oracle / SME Board).
  - Model-independence enforcement separating Tutor Agent generation from Socratic Score grading.
- **Feature 12 (F12): Anonymized Analytics & Longitudinal Metrics**:
  - Primary, secondary, and proxy metric classification.
  - Out-of-enclave anonymized analytics layer for 28-day retention and delayed transfer tracking.
  - Rigorous learner-level randomized experiment design ($N \ge 200$ per arm).
- **Feature 13 (F13): Tiered Metacognitive Micro-Teaching Loops**:
  - Tier 1 Retrieval-Teaching micro-loop (routine Socratic practice back-explanation without credentialing).
  - Tier 2 Feynman Protocol / Turing Novice credentialing gate.
  - Scaffolding *how* to teach rather than supplying answers [10] and requiring real explanation delivery [11].

### 3.2 Persona Mapping Matrix

| Persona | Relevant Features | Key Interactions & Value Realization |
| :--- | :--- | :--- |
| **Alex (Learner)** | F8, F10, F12, F13 | Receives perfectly calibrated Socratic challenge ($\phi$), practice via Tier 1 micro-loops, experience zero streak-nag notifications, and develops metacognitive self-calibration ($\text{Calibration}_t$). |
| **Elena (Employer)** | F9, F11, F12 | Gains confidence that certified candidate mastery reflects delayed retention and transfer performance rather than gameable platform engagement or inflated LLM grading. |
| **Dr. Marcus (Curator)** | F8, F11, F12 | Ingests new domain curricula with instant Poincaré cold-start skill seeding; reviews automated misconception node clusters linked to canonical RAG citations. |
| **Sophia (SME Oracle)**| F11, F13 | Receives escalated failure-mode cases (reward hacking, sycophancy, Turing Novice drift) on the SME dispute board for blinded review. |

### 3.3 SLA & KPI Updates (`PRD.md` §4)

Add the following rows to the SLA & KPI tables:
- **Diagnostic Loop SLA**: Triggered within 1 turn when 95% credible interval width $> 0.30$.
- **Model Independence Verification**: 100% enforcement of separate model families for dialogue rendering vs score grading.
- **Notification Scheduling Compliance**: 0% notifications triggered by session-absence duration alone.
- **Experiment Power Sample Size**: $N \ge 200$ learners per arm for minimum 2-week learning gain and 8-week retention trials.

---

## 4. `Roadmap.md` Phased Execution & Deliverable Blueprint (R4, R7)

### 4.1 Phased Implementation Strategy for §§7–12
To honor the Open Question in §7.5 while maintaining a complete final spec:
- **Phase 6: Pedagogical Engine Core — Structured Knowledge Tracing, ZPD & Micro-Loops (Weeks 21 – 24)**:
  - Implement Layer (a) (Neo4j Beta mastery distributions) and Layer (c) (Poincaré cold-start prior seeding).
  - Deploy ZPD friction index $\phi = 1 - P(\text{correct})$, notification scheduler rule engine, and Tier 1 Retrieval-Teaching micro-loops.
- **Phase 7: Advanced RL Reward Engine, Model Independence & Latent KT Layer (Weeks 25 – 28)**:
  - Implement Layer (b) (Dialogue-native latent KT head using accumulated transcript volume).
  - Deploy Director multi-stage RL reward engine $R$, dual-model independence router, 8-class failure mode monitors, and out-of-enclave anonymized analytics layer.

### 4.2 Deliverables Breakdown

- **D6.1 Structured Beta-KT & Poincaré Prior Engine**: Neo4j Beta property tracking and Poincaré distance-weighted cold-start prior algorithm.
- **D6.2 ZPD Friction & Notification Rule Engine**: $\phi$ calculation service and strict skill-decay notification scheduler.
- **D6.3 Tier 1 Micro-Teaching Loop Harness**: Tutor Agent prompt extension for routine Socratic back-explanations.
- **D7.1 Multi-Stage RL Reward Engine & Blocklist Validator**: Multi-term reward calculator $R$ with metric blocklist validation.
- **D7.2 Model Independence & Dual-Model Router**: Decoupled LLM routing pipeline for dialogue vs grading.
- **D7.3 Latent Dialogue KT Head**: Fine-tuned Next Token Knowledge Tracing model trained on accumulated dialogue transcripts.
- **D7.4 Failure-Mode Audit & SME Escalation Pipeline**: Automated detection for reward hacking, sycophancy, and Turing Novice drift.
- **D7.5 Out-of-Enclave Anonymized Analytics Service**: Aggregate data pipeline for 28-day retention and learner-randomized trials.

### 4.3 Acceptance Tests Per Phase

#### Phase 6 Acceptance Tests:
1. **Cold-Start Poincaré Seeding Test**: Ingest new skill node; verify initial Beta prior is derived from nearest neighbors weighted by $e^{-d_{\mathbb{B}}}$ with $d_{\mathbb{B}} > 0$.
2. **ZPD Friction Calibration**: Verify target friction $\phi \in [0.45, 0.65]$ maintains actual user miss rate between 35% and 55%.
3. **Notification Engine Compliance**: Simulate 30 days of inactivity with 0 decayed skills; verify zero push notifications are generated.

#### Phase 7 Acceptance Tests:
1. **Reward Blocklist Enforcement**: Inject `streak_length` parameter into Director reward pipeline; verify immediate exception and transaction abort.
2. **Model Independence Verification**: Confirm dialogue generation API key/family is strictly isolated from grading pass API key/family.
3. **Latent KT Performance Benchmark**: Compare Next Token KT head against baseline Beta-tracking on held-out transcripts; confirm superior AUC for transfer prediction.

---

## 5. `State.md` Readiness Matrix & SRI Extension Blueprint (R5, R7)

### 5.1 System Readiness Index (SRI) Table Updates
Add 6 new entries to Section 1 of `State.md`:

| Subsystem Module | Target Readiness | Current Readiness | Health Status | Key Operational Blockers / Verification Notes |
| :--- | :--- | :--- | :--- | :--- |
| **Learner Model / Knowledge Tracing Engine** | 100% | **0%** | `SPEC_COMPLETE` | Three-layer KT architecture (§7) specified; Beta(α,β) properties, Poincaré cold-start prior, and misconception graph schema fully documented. |
| **Multi-Stage RL Reward Engine** | 100% | **0%** | `SPEC_COMPLETE` | Multi-term reward formula $R$ (§8), metric blocklist rule engine, and 4-stage training path specified. |
| **ZPD & Friction Calibration Engine** | 100% | **0%** | `SPEC_COMPLETE` | Measurable friction $\phi = 1 - P(\text{correct})$ (§9), upper-bound ZPD targeting, and notification scheduler hard rule specified. |
| **Failure-Mode & Guardrail Matrix Engine** | 100% | **0%** | `SPEC_COMPLETE` | 8-class failure mode detection/response/escalation matrix (§10) and empirical citations [7][8][9] integrated. |
| **Evaluation & Anonymized Analytics Layer**| 100% | **0%** | `SPEC_COMPLETE` | Primary/secondary/proxy metrics (§11) and out-of-enclave aggregate analytics gap (§11.4) specified. |
| **Metacognition & Micro-Teaching Engine** | 100% | **0%** | `SPEC_COMPLETE` | Two-tier micro-loop architecture (§12) and teaching-scaffold literature constraints [10][11] specified. |

### 5.2 Architectural Component Readiness Matrix Updates
Add to Section 2 of `State.md`:
- `Learner State Vector` -> `Extended POMDP (Beta + Misconception)` -> `SPEC_COMPLETE`
- `Reward Engine` -> `KL-Anchored Multi-Term R` -> `SPEC_COMPLETE`
- `Grading Isolation` -> `Dual-Family Model Router` -> `SPEC_COMPLETE`
- `Notification Scheduler` -> `Skill-Decay Gated Rule Engine` -> `SPEC_COMPLETE`
- `Analytics Pipeline` -> `Out-of-Enclave Anonymized Layer` -> `SPEC_COMPLETE`

---

## 6. `context.md` Architectural Boundaries Blueprint (R6, R7)

### 6.1 New Mandatory Architectural Boundaries
Add to Section 1 & Section 2 of `context.md`:
1. **Model Independence Rule (§8.4)**: Socratic Score grading model must NOT share weights or model family with Tutor Agent or Red Team Agent to prevent self-grading sycophancy bias [9].
2. **Reward Metric Blocklist (§8.2)**: Time-on-platform, streak length, session frequency, raw message count, in-the-moment satisfaction, and completion percentage are strictly prohibited from appearing as terms in reward formula $R$.
3. **Notification Scheduling Hard Constraint (§9.2)**: Notification scheduler must take skill-decay state $M(t)$ as input and MUST NOT take session-absence duration as an independent input.
4. **Out-of-Enclave Anonymized Analytics Boundary (§11.4)**: Longitudinal metrics (28-day retention, delayed transfer, learner-level trials) require an anonymized analytics layer residing outside the per-user enclave trust boundary (§2).

### 6.2 Project File Artifact Index Update
Update Section 3 table in `context.md` to reflect version increments (`1.3.0` for core docs, `1.2.0` for `Roadmap.md`) and document the addition of `anonymized_analytics_schema.json` and pedagogical contracts.

---

## 7. Cross-Document Consistency Matrix & Evidence Chain

```
               ┌─────────────────────────────────────────────────────────┐
               │         Pedagogical Engine Source Spec (§§7-12)         │
               └────────────────────────────┬────────────────────────────┘
                                            │
       ┌──────────────────┬─────────────────┼──────────────────┬──────────────────┐
       ▼                  ▼                 ▼                  ▼                  ▼
┌──────────────┐   ┌──────────────┐  ┌──────────────┐   ┌──────────────┐   ┌──────────────┐
│architecture  │   │    TRD.md    │  │    PRD.md    │   │  Roadmap.md  │   │  State.md &  │
│ .md (§§7-12) │   │ (Contracts)  │  │(Features F8+)│   │(Phases 6 & 7)│   │  context.md  │
└──────┬───────┘   └──────┬───────┘  └──────┬───────┘   └──────┬───────┘   └──────┬───────┘
       │                  │                 │                  │                  │
       └──────────────────┴─────────────────┴──────────────────┴──────────────────┘
                                 Cross-Document Verification Linkages
```

- **Component Naming Consistency**:
  - `System 1 Socratic Tutor` (used consistently in `architecture.md` §1, `TRD.md` §2.2, `PRD.md` F2, `Roadmap.md` Phase 2, `State.md`, `context.md`).
  - `System 2 Director RL Agent` (used consistently across all docs).
  - `Red Team Adversary Agent` (used consistently across all docs).
  - `Neo4j Hybrid Graph-Vector DB` & `Poincaré Disk Distance d_B` (used consistently across all docs).
  - `GCP Confidential Space` & `tee_attestation_hash` (used consistently across all docs).
  - `Cairo 1.0 zk-STARK Prover` & `skill_mastery.cairo` (used consistently across all docs).
  - `Proof of Teaching Index (PoTI)` (normalized scale $0.0 - 1.0$, threshold $\ge 0.85$).

---

## 8. Formatting & Style Compliance Checklist

- [x] **Top H1 Headers**: Dual `#` H1 lines at the top of every edited file (no extra H1 added, existing structure preserved).
- [x] **Section Separators**: `---` between all H2 sections.
- [x] **Metadata**: Bold key-value pairs (`**Key**: Value`) under top headers. No YAML frontmatter.
- [x] **Footer**: Italicized `*End of <filename>*` at end of every file.
- [x] **Cross-References**: Backtick-wrapped filenames (e.g. `architecture.md`). No markdown hyperlinks.
- [x] **Math**: Inline LaTeX `$ ... $` and display LaTeX `$$ ... $$`. Proper `\text{}`, `\mathbf{}`, `\mathbb{}` usage.
- [x] **Tables**: GFM pipe tables with `:---` left-alignment and bold headers.
- [x] **Feature & Deliverable Labels**: Continuing `FN` in PRD (F8–F13) and `D<Phase>.<N>` in Roadmap.
- [x] **Open Questions**: Preserved as marked blockquote callouts in `architecture.md` (§7.5, §8.5).
- [x] **Version Numbers**: Increment minor versions (`1.2.0` -> `1.3.0`, `1.1.0` -> `1.2.0`).

---

## 9. Actionable Next Steps for Implementer Agents

1. **Implementer 1 (`teamwork_preview_implementer_m5_1`)**:
   - Update `architecture.md` to version `1.3.0` by appending H3 subsections `### 7.` through `### 12.` under `## Dedicated Subsystem Specifications`, updating diagrams/tables, and adding References [1]–[11].
   - Update `TRD.md` to version `1.3.0` by adding Neo4j misconception schema, extended state TypedDict, Beta/Poincaré algorithms, reward calculator contract, model independence interface, and notification scheduler code.

2. **Implementer 2 (`teamwork_preview_implementer_m5_2`)**:
   - Update `PRD.md` to version `1.3.0` by appending Features F8–F13, persona mappings, SLAs, and KPIs.
   - Update `Roadmap.md` to version `1.2.0` by adding Phase 6 and Phase 7 deliverables (`D6.1`–`D7.5`) and acceptance tests.
   - Update `State.md` to version `1.3.0` and `context.md` to version `1.3.0` with new subsystem readiness entries and mandatory architectural boundaries.

---
*End of analysis.md*
