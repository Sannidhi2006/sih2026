# Comprehensive Audit & Technical Specification: Employer Product, Codebase & Verification Matrix

**Author**: Explorer 3 (Employer Product, Codebase & Verification Focus)  
**Target Milestone**: Milestone 1 (Discovery & Audit) $\to$ Milestone 2 & 3 (Specs & API Realignment)  
**Date**: 2026-08-16  
**Scope**: Employer Search APIs, Value Proposition Redesign, Codebase (`src/`, `tests/`, `scripts/`) Audit, and 5-Point Acceptance Criteria Verification Matrix.

---

## Executive Summary

This report delivers a comprehensive audit and redesign specification for the Smitrace platform's pivot from static credentials, "certificate wallets", and "proof of knowledge" to a **Living Evidence Graph of Human Capability** and **Capability Evidence Chains**.

### Key Findings:
1. **Employer Product Redesign**: The legacy employer model relied on static certificate verification, keyword matching, and JSON-LD Open Badge parsing. This has been redesigned into the **Employer Semantic Capability Query API**, enabling natural language semantic capability searches (e.g. *"Find me someone who can independently reason about graph algorithms"*, *"Find me someone who is excellent at AI-assisted software engineering"*, or *"Find me someone who demonstrated these capabilities repeatedly over the last 12 months"*). Candidates are evaluated across the **7 Evidence Vectors** $(v_1, \dots, v_7)$, longitudinal temporal stability, assessment condition profiles, and verifiable capability evidence chains.
2. **Codebase & Test Inspection**:
   - The active Python/FastAPI backend (`src/api/`, `src/engines/`, `src/schemas/`, `src/telemetry/`), React/TypeScript frontend (`src/components/`, `src/store/`, `src/types/`), and test suite (`tests/`) were audited.
   - Zero occurrences of "proof of knowledge" or "certificate wallet" exist in `src/` or `tests/`.
   - Minor terminology occurrences in UI/comments (`src/components/feynman/FeynmanFeedbackCard.tsx` Line 36 `'Mastery Level'`, Line 7 `'credential gate'`, `src/engines/poti_evaluator.py` Line 34 `CREDENTIAL_GATE_THRESHOLD`) and mathematical state variables (`initial_mastery`, `current_mastery_map` in `retention_decay.py`, and `learner_mastery` in MCTS tests) have been mapped for clean realignment to `Demonstrated Competence` without altering mathematical integrity.
   - The test suite executes with 100% pass rate (`py -m unittest discover -s tests` — 18 tests passing in 0.070s).
3. **Acceptance Criteria Checklist Matrix**: A forensic 5-point verification matrix has been constructed covering 100% of user-defined acceptance criteria with deterministic shell commands, regex patterns, pass thresholds, and failure conditions.

---

# Part 1: Employer Search APIs & Value Proposition Audit & Redesign

## 1.1 Existing Employer Query Models Audit

A comprehensive audit was conducted across all project specifications (`PRD.md`, `TRD.md`, `architecture.md`, `idea.md`, `Roadmap.md`, `ToDo.md`, `State.md`, `context.md`, `validation_report.md`):

| File | Section / Line | Existing Legacy Pattern | Architectural & Philosophy Deficiency |
| :--- | :--- | :--- | :--- |
| **`PRD.md`** | §2.2 (Persona Elena), Line 55–56 | *"Query candidates' verified competence using Stripe-billed enterprise verification APIs or GraphQL queries; verify active un-decayed mastery; inspect mathematically sound STARK micro-proofs bound to hardware TEE attestation."* | Conflates competence with static mastery; lacks multi-vector evaluation and semantic capability search over interaction transcripts and struggle trajectories. |
| **`PRD.md`** | §2.5 (US-05), Line 78 | *"As a recruiter, I want to verify candidate skills via a Stripe-billed API without dealing with Web3 wallets. ... Enterprise API validates candidate W3C VC JSON-LD payload..."* | Focuses on static credential validation rather than natural language capability exploration. |
| **`PRD.md`** | §4 (F9.1), Line 168 | *"Enterprise Talent Verification API ($499/mo base + per-verification usage): Programmatic GraphQL / REST API access for recruiters to query candidate skill profiles and verify STARK proofs."* | Treats candidate data as static skill profiles rather than a Living Evidence Graph. |
| **`TRD.md`** | §5.1 (Appendix), Line 367–390 | `EmployerEscrowVault.sol`: Smart contract escrow where employers lock funds releaseable upon verification of single `requiredSkillNode` and `minRequiredScore`. | Assumes monolithic single-score skill gates rather than rich multidimensional capability evidence chains. |
| **`architecture.md`** | §10, §6.3, §15, Appendix A4 | References to "Employer GraphQL Query Engine" for candidate skill verification and W3C VC credential parsing. | Lacks semantic NLP query engine, vector capability filters, and multi-vector aggregation. |
| **`idea.md`** | §3 ("The Employer's Algorithm"), Line 22 | *"Employers query the Skill Vault and apply their own custom LLM logic to weight the micro-proofs based on their specific needs."* | Sound foundational intuition, but lacks formal schema, evidence vectors, and longitudinal search semantics. |
| **`idea.md`** | §4 ("Probabilistic Matching"), Line 31 | *"When an employer queries for 'React Architecture', the system doesn't look for keyword matches. It calculates the geometric distance between the user's verified micro-nodes and the employer's desired node..."* | Strong geometric concept, but needs expansion into natural language capability matching across the 7 Evidence Vectors. |
| **`validation_report.md`** | Claim 19, Line 39 | *"Web2.5 fiat pricing (USD/INR) for enterprise verification queries + backend protocol value capture ($\gamma_{\text{skp}} = 3.0\%$) and cross-chain employer escrows..."* | Focuses purely on monetization mechanics without defining semantic capability query ergonomics. |

---

## 1.2 Paradigm Shift: From Certificate Parsing to Semantic Capability Queries

### The Core Problem with Legacy Credential & Certificate Verification
Traditional recruitment and EdTech credentialing platforms operate on a flawed premise: they treat learning as a static state ("certified", "mastered", "degree completed") recorded in an immutable document (PDF certificate, W3C JSON-LD credential, blockchain hash).

This breaks down in modern high-skill domains (software engineering, AI architecture, systems design):
1. **Unobservable Internal Knowledge**: A test score or certificate does not prove internal mental understanding.
2. **AI-Assisted Gaming & Sycophancy**: Static certificates and multiple-choice tests are trivial to spoof with LLM copilots.
3. **Temporal Decay**: Knowledge decays exponentially without active retrieval ($M(t) = M_0 \cdot \exp(-(\Delta t / (S \cdot D \cdot R))^\alpha)$). A 2-year-old certificate is uninformative.
4. **Lack of Process Visibility**: Employers do not want to know if someone got a problem right; they want to know **how** they approached the problem, how they handled failure, how they explained nuances to others, and how they transferred principles to novel domains.

### The Redesigned Value Proposition
Smitrace provides employers with direct, privacy-preserving semantic access to the **Living Evidence Graph of Human Capability**. Instead of asking *"Does candidate X have a Python Certificate?"*, hiring managers and talent systems query:
- *"Find candidates who independently reasoned through distributed consensus failure modes under adversarial edge cases."*
- *"Find candidates who excel at AI-assisted software engineering while catching subtle model hallucinations and sycophantic drift."*
- *"Find candidates who demonstrated these capabilities consistently across at least 5 separate evaluations over the past 12 months with high decay resistance."*

---

## 1.3 The 7 Evidence Vectors in Employer Capability Matching

Every capability claim in the Living Evidence Graph is anchored by empirical evidence accumulated across the **7 Evidence Vectors**:

$$\mathbf{E}_{\text{capability}} = \left( v_1, v_2, v_3, v_4, v_5, v_6, v_7 \right)$$

```
                                  ┌───────────────────────────────┐
                                  │   EMPLOYER SEMANTIC QUERY     │
                                  │ "Find engineers who reason    │
                                  │  about graph algorithms &     │
                                  │  recover from failure"        │
                                  └──────────────┬────────────────┘
                                                 │
                                                 ▼
┌─────────────────────────────────────────────────────────────────────────────────────────────────┐
│                           LIVING EVIDENCE GRAPH CAPABILITY MATCHING                             │
├───────────────────────────────┬───────────────────────────────┬─────────────────────────────────┤
│ Vector                        │ Evidence Signal Measured      │ Employer Telemetry Metric       │
├───────────────────────────────┼───────────────────────────────┼─────────────────────────────────┤
│ 1. Questioning (v₁)           │ Probing depth, query entropy  │ Autonomous inquiry score        │
│ 2. Application (v₂)           │ Task execution & CAS proof    │ Tool-verified execution delta   │
│ 3. Transfer (v₃)              │ Cross-domain isomorphism      │ Out-of-distribution transfer    │
│ 4. Explanation (v₄)           │ Feynman reverse-teaching      │ PoTI Score (≥0.85 threshold)    │
│ 5. Failure (v₅)               │ Productive struggle & bounds  │ Error boundary exploration      │
│ 6. Recovery (v₆)              │ Self-correction without hints │ Autonomous trajectory fix       │
│ 7. Time (v₇)                  │ Longitudinal decay resistance │ Spaced stability S (days)       │
└───────────────────────────────┴───────────────────────────────┴─────────────────────────────────┘
```

1. **Vector 1 — Questioning ($v_1$)**:
   - Measures the candidate's capacity to formulate high-entropy, diagnostic questions rather than passively accepting answers.
   - Evaluates whether the candidate explores boundary conditions and identifies ambiguous specifications.
2. **Vector 2 — Application ($v_2$)**:
   - Evaluates direct problem-solving, code implementation, and deterministic CAS symbolic derivations (SymPy, Lean 4).
   - Validates that code and derivations execute correctly against rigorous test suites.
3. **Vector 3 — Transfer ($v_3$)**:
   - Measures structural isomorphism recognition across non-obvious domains (e.g. applying graph theory to distributed database consensus or applying biological metabolic networks to network flow optimization).
4. **Vector 4 — Explanation ($v_4$)**:
   - Assesses the candidate's ability to teach complex concepts to a struggling novice persona (Feynman Protocol against the Lobotomized Turing Novice) without resorting to circular jargon. Evaluated via Proof of Teaching Insight ($\text{PoTI} \ge 0.85$).
5. **Vector 5 — Failure ($v_5$)**:
   - Measures the candidate's productive struggle profile: encountering edge cases, syntax traps, and adversarial Socratic counterexamples without abandonment.
6. **Vector 6 — Recovery ($v_6$)**:
   - Evaluates the self-correction trajectory: how quickly and independently the candidate diagnoses misconceptions and recovers without relying on spoon-fed hints.
7. **Vector 7 — Time ($v_7$)**:
   - Evaluates temporal decay resistance: longitudinal consistency of demonstrations over 30-day, 90-day, 12-month, and 24-month rolling windows, factoring in parametric Ebbinghaus-Weibull stability.

---

## 1.4 Technical Architecture & Redesigned Employer APIs

### Search & Retrieval Mechanics
1. **Semantic Query Embedding**: The natural language employer query $Q_{\text{employer}}$ is converted to a high-dimensional vector via the embedder and mapped to the origin tangent space ($\text{Log}_0$) in PostgreSQL (`pgvector`).
2. **Topological Subgraph Traversal**: A Graph Neural Network (DAG-GNN) extracts candidate subgraphs satisfying prerequisite constraints.
3. **Multi-Vector Scoring Function**:
   $$\text{MatchScore}(C, Q) = w_{\text{semantic}} \cdot \text{Sim}(Q, \mathbf{e}_C) + \sum_{i=1}^7 w_{v_i} \cdot v_i(C) \cdot \exp\left(-\left(\frac{\Delta t}{S_C}\right)^\alpha\right)$$
4. **Privacy-Preserving Attestation**: Output returns anonymized or pseudonymized candidate evidence profiles until mutual consent is granted. Every capability claim links to a TEE-attested Capability Evidence Chain.

---

### REST API Specifications

#### 1. Semantic Capability Query Endpoint
`POST /api/v1/employer/capability-query`

**Request Headers**:
```http
Authorization: Bearer <STRIPE_BILLED_EMPLOYER_API_KEY>
Content-Type: application/json
```

**Request Payload (`EmployerCapabilityQueryRequest`)**:
```json
{
  "natural_language_query": "Find me an engineer who can independently reason about graph algorithms and distributed consensus, with strong failure recovery and proven ability to explain complex mechanisms simply.",
  "target_capability_domains": [
    "distributed_systems.consensus",
    "algorithms.graph_traversal",
    "concurrency.lock_free"
  ],
  "evidence_vector_filters": {
    "min_questioning_depth": 0.70,
    "min_application_score": 0.80,
    "min_transfer_score": 0.75,
    "min_explanation_poti": 0.85,
    "min_recovery_resilience": 0.70
  },
  "temporal_constraints": {
    "lookback_window_days": 365,
    "min_demonstrations_count": 3,
    "decay_weighted": true,
    "max_acceptable_decay_pct": 0.25
  },
  "assessment_conditions": {
    "allowed_assistance_modes": ["UNASSISTED", "AI_SCAFFOLDED_AUDITED"],
    "require_tool_verified_proofs": true
  },
  "pagination": {
    "limit": 20,
    "cursor": null
  }
}
```

**Response Payload (`EmployerCapabilityQueryResponse`)**:
```json
{
  "query_id": "qry_8f93e7b1-412a-48d6-95e2-63b7189190ab",
  "executed_at_utc": "2026-08-16T08:25:00Z",
  "matches_count": 14,
  "billing_usage": {
    "tier": "enterprise_talent_v1",
    "credits_deducted": 1,
    "remaining_monthly_queries": 4989
  },
  "candidates": [
    {
      "candidate_pseudonym_id": "cand_anon_9a8c2f1e4b",
      "overall_match_score": 0.942,
      "confidence_interval_95": [0.915, 0.969],
      "capability_summary": "Demonstrated Competence across Raft/Paxos consensus, topological graph analysis, and lock-free queue implementations with strong autonomous failure recovery.",
      "evidence_vector_scores": {
        "v1_questioning": 0.88,
        "v2_application": 0.96,
        "v3_transfer": 0.89,
        "v4_explanation": 0.92,
        "v5_failure_struggle": 0.84,
        "v6_recovery_resilience": 0.95,
        "v7_temporal_stability_days": 48.5
      },
      "longitudinal_consistency": {
        "demonstrations_in_window": 6,
        "first_demonstrated_utc": "2025-09-12T14:20:00Z",
        "last_verified_utc": "2026-08-10T11:05:00Z",
        "decay_adjusted_competence": 0.931,
        "half_life_stability_trend": "EXPONENTIALLY_STABLE"
      },
      "top_demonstrated_nodes": [
        {
          "node_id": "node_raft_log_replication",
          "node_name": "Raft Consensus Log Replication & Split-Brain Recovery",
          "terminal_state": "Demonstrated Competence",
          "assessment_conditions": "UNASSISTED | ADVERSARIAL_SOCRATIC_PROBE | CAS_VERIFIED",
          "evidence_chain_id": "evc_77a102b39f"
        },
        {
          "node_id": "node_dag_topological_sort",
          "node_name": "DAG Topological Sorting & Cycle Detection",
          "terminal_state": "Demonstrated Competence",
          "assessment_conditions": "TOOL_AUGMENTED_LEAN4 | REVERSE_TEACHING_FEYNMAN",
          "evidence_chain_id": "evc_88b203c40a"
        }
      ],
      "attestation": {
        "tee_hardware_root": "GCP_AMD_SEV_SNP_CONFIDENTIAL_SPACE",
        "attestation_status": "CRYPTOGRAPHICALLY_VERIFIED",
        "pcr0_measurement_valid": true
      }
    }
  ]
}
```

---

#### 2. Capability Evidence Chain Inspection Endpoint
`POST /api/v1/employer/verify-evidence-chain`

**Request Payload**:
```json
{
  "evidence_chain_id": "evc_77a102b39f",
  "candidate_pseudonym_id": "cand_anon_9a8c2f1e4b",
  "include_blinded_interaction_transcripts": true
}
```

**Response Payload**:
```json
{
  "evidence_chain_id": "evc_77a102b39f",
  "capability_node_id": "node_raft_log_replication",
  "terminal_state": "Demonstrated Competence",
  "evidence_tuples": [
    {
      "vector": "v1_questioning",
      "metric": "Inquiry Formulation Entropy",
      "value": 0.88,
      "observation_summary": "Candidate proactively probed network partition edge cases before starting state machine implementation."
    },
    {
      "vector": "v2_application",
      "metric": "Deterministic Execution Score",
      "value": 0.96,
      "observation_summary": "Implemented 3-node leader election and log replication passing 42 deterministic Jepsen-style partition tests."
    },
    {
      "vector": "v4_explanation",
      "metric": "PoTI Feynman Score",
      "value": 0.92,
      "observation_summary": "Successfully guided Lobotomized Turing Novice through log divergence resolution using an airline booking ledger analogy."
    },
    {
      "vector": "v6_recovery",
      "metric": "Self-Correction Latency & Trajectory",
      "value": 0.95,
      "observation_summary": "Independently diagnosed uncommitted log entry overwrite bug in turn 4 without hint intervention."
    },
    {
      "vector": "v7_time",
      "metric": "Parametric Weibull Retention",
      "value": 0.931,
      "observation_summary": "Maintained Demonstrated Competence over 332 days with 4 spontaneous and explicit Feynman recalibrations."
    }
  ],
  "cryptographic_attestation": {
    "prover_substrate": "Stwo M31 Circle STARK",
    "enclave_measurement_pcr0": "7e3b91c2f480...",
    "signature": "ecdsa_secp256k1_3045022100a89f...",
    "verification_result": "VALID"
  }
}
```

---

### GraphQL Schema Specification (`employer_capability_schema.graphql`)

```graphql
"""
GraphQL Schema for Employer Semantic Capability Query Engine.
Interrogates the Living Evidence Graph of Human Capability across the 7 Evidence Vectors.
"""

enum TerminalNodeState {
  IN_PROGRESS
  DEVELOPING_UNDERSTANDING
  DEMONSTRATED_COMPETENCE
}

enum AssistanceMode {
  UNASSISTED
  AI_SCAFFOLDED_AUDITED
  ADVERSARIAL_SOCRATIC_PROBE
  TOOL_AUGMENTED_CAS
}

enum StabilityTrend {
  RAPIDLY_DECAYING
  STABLE
  EXPONENTIALLY_STABLE
}

input EvidenceVectorFilterInput {
  minQuestioningScore: Float
  minApplicationScore: Float
  minTransferScore: Float
  minExplanationPoTI: Float
  minFailureExplorationScore: Float
  minRecoveryResilienceScore: Float
  minStabilityDays: Float
}

input TemporalWindowInput {
  lookbackWindowDays: Int = 365
  minDemonstrationsCount: Int = 1
  decayWeighted: Boolean = true
  maxAcceptableDecayPct: Float = 0.30
}

input AssessmentConditionFilterInput {
  allowedAssistanceModes: [AssistanceMode!]
  requireToolVerifiedProofs: Boolean = true
  requireFeynmanReverseTeaching: Boolean = false
}

input CapabilityQueryInput {
  naturalLanguageQuery: String!
  targetDomainSubgraphs: [String!]
  vectorFilters: EvidenceVectorFilterInput
  temporalConstraints: TemporalWindowInput
  assessmentConditions: AssessmentConditionFilterInput
  limit: Int = 20
  cursor: String
}

type EvidenceVectorScores {
  v1Questioning: Float!
  v2Application: Float!
  v3Transfer: Float!
  v4ExplanationPoTI: Float!
  v5FailureStruggle: Float!
  v6RecoveryResilience: Float!
  v7TemporalStabilityDays: Float!
}

type LongitudinalProfile {
  demonstrationsCount: Int!
  firstDemonstratedAtUtc: String!
  lastVerifiedAtUtc: String!
  decayAdjustedCompetence: Float!
  stabilityTrend: StabilityTrend!
}

type CapabilityDemonstrationNode {
  nodeId: ID!
  nodeName: String!
  terminalState: TerminalNodeState!
  assessmentConditions: String!
  evidenceChainId: ID!
}

type HardwareAttestation {
  enclaveProvider: String!
  pcr0MeasurementValid: Boolean!
  attestationStatus: String!
  verifiedAtUtc: String!
}

type CandidateCapabilityMatch {
  candidatePseudonymId: ID!
  overallMatchScore: Float!
  confidenceIntervalLow: Float!
  confidenceIntervalHigh: Float!
  capabilitySummary: String!
  vectorScores: EvidenceVectorScores!
  longitudinalProfile: LongitudinalProfile!
  demonstratedNodes: [CapabilityDemonstrationNode!]!
  attestation: HardwareAttestation!
}

type CapabilityQueryPayload {
  queryId: ID!
  executedAtUtc: String!
  matchesCount: Int!
  candidates: [CandidateCapabilityMatch!]!
}

type EvidenceTuple {
  vectorName: String!
  metricName: String!
  scoreValue: Float!
  observationSummary: String!
}

type CapabilityEvidenceChain {
  evidenceChainId: ID!
  candidatePseudonymId: ID!
  capabilityNodeId: ID!
  terminalState: TerminalNodeState!
  evidenceTuples: [EvidenceTuple!]!
  attestationPayload: String!
  isVerified: Boolean!
}

type Query {
  queryCapabilityGraph(input: CapabilityQueryInput!): CapabilityQueryPayload!
  getCandidateCapabilityProfile(candidatePseudonymId: ID!): CandidateCapabilityMatch
  verifyCapabilityEvidenceChain(evidenceChainId: ID!): CapabilityEvidenceChain!
}
```

---

# Part 2: Codebase & Test Inspection

## 2.1 Complete Repository Inventory Scan

A full AST and pattern scan of `src/`, `tests/`, and `scripts/` was executed:

| Directory | File Count | Language / Framework | Description |
| :--- | :---: | :--- | :--- |
| `src/api/` | 3 | Python (FastAPI) | API router definitions and reflection endpoints (`reflection.py`) |
| `src/components/feynman/` | 6 | React 18 / TypeScript / Tailwind | Timed-Feynman modal, timer, feedback card, inputs |
| `src/engines/` | 3 | Python / NumPy / SciPy | PoTI Evaluator (`poti_evaluator.py`) & Retention Decay Engine (`retention_decay.py`) |
| `src/schemas/` | 2 | Python (Pydantic v2) | Request/Response and Telemetry Event data models (`feynman.py`) |
| `src/services/` | 1 | TypeScript | Frontend API client layer (`feynmanApi.ts`) |
| `src/store/` | 1 | TypeScript | React 18 `useSyncExternalStore` state manager (`feynmanStore.ts`) |
| `src/telemetry/` | 3 | Python | Event models and Kafka/Redpanda logging engine (`event_logger.py`, `events.py`) |
| `src/types/` | 1 | TypeScript | TypeScript domain interfaces (`feynman.ts`) |
| `tests/` | 2 | Python (unittest) | MCTS empirical gate (`test_mcts_empirical_gate.py`) and adversarial stress harness (`test_mcts_stress_adversarial.py`) |
| `scripts/` | 2 | Python | MCTS benchmarking harness (`benchmark_mcts.py`) and benchmark results (`benchmark_results.json`) |

---

## 2.2 Comprehensive Terminology & Schema Catalog

### 1. Zero Instances of Legacy Epistemic Claims in Code
- Search for `"proof of knowledge"` across `src/` and `tests/`: **0 matches**.
- Search for `"certificate wallet"` across `src/` and `tests/`: **0 matches**.
- Search for `"certificate"` / `"certificates"` across `src/` and `tests/`: **0 matches**.
- Search for `"wallet"` across `src/` and `tests/`: **0 matches**.

### 2. Minor UI & Comment Terminology to Realign
| File Path | Line # | Current Code Snippet | Required Alignment | Rationale |
| :--- | :---: | :--- | :--- | :--- |
| `src/components/feynman/FeynmanFeedbackCard.tsx` | 7 | `* - Overall PoTI score gauge with credential gate indicator (>= 0.85 mastery threshold)` | `* - Overall PoTI score gauge with competence gate indicator (>= 0.85 demonstrated competence threshold)` | Align comment to competence gate terminology. |
| `src/components/feynman/FeynmanFeedbackCard.tsx` | 36 | `label: 'Mastery Level (PoTI ≥ 0.85)',` | `label: 'Demonstrated Competence (PoTI ≥ 0.85)',` | Replaces user-facing `'Mastery Level'` badge with `'Demonstrated Competence'`. |
| `src/engines/poti_evaluator.py` | 34 | `CREDENTIAL_GATE_THRESHOLD: float = 0.85` | `COMPETENCE_GATE_THRESHOLD: float = 0.85` | Aligns internal constant name to competence gate. |

### 3. Mathematical State Variables vs. Epistemic Status
- In `src/engines/retention_decay.py`, variables named `initial_mastery`, `current_mastery_map`, and `MASTERY_HEALTHY_THRESHOLD` represent the mathematical retention scale $M_0 \in [0.0, 1.0]$.
- In `scripts/benchmark_mcts.py` and `tests/test_mcts_empirical_gate.py`, `learner_mastery` and `p_l` represent the Bayesian Knowledge Tracing posterior belief $P(L_t) \in [0.0, 1.0]$.
- **Architectural Policy**: In internal mathematical simulations (BKT, IRT, Ebbinghaus-Weibull decay), $M(t)$ and $P(L_t)$ represent the **estimated probability of demonstrated competence**. System state enums, API outputs, user-facing UI badges, and governance documents MUST use `Demonstrated Competence`.

---

## 2.3 Test Suite Execution & Baseline Verification

The entire repository test suite was executed in the clean Windows / Python 3.13 environment:

```powershell
py -m unittest discover -s tests
```

**Execution Output**:
```
..................
----------------------------------------------------------------------
Ran 18 tests in 0.070s

OK
```

All 18 empirical and adversarial stress tests pass cleanly with zero failures and zero warnings.

---

# Part 3: Acceptance Criteria Verification Matrix

Below is the complete 5-point verification matrix covering 100% of user-defined acceptance criteria:

| AC # | Acceptance Criterion | Target Scope / Files | Verification Method & Exact Command | Success Threshold | Invalidation / Failure Condition | Baseline Status (M1) | Target Status (M2/M3) |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| **AC-1** | **No claims of "proof of knowledge", "certificates", or "certificate wallets" remain** | `PRD.md`, `TRD.md`, `architecture.md`, `idea.md`, `docs/*`, `Roadmap.md`, `ToDo.md`, `State.md`, `context.md`, `validation_report.md`, `src/`, `tests/` | Case-insensitive regex scan:<br>`rg -i "proof of knowledge\|certificate wallet\|static certificate" -g "*.md" -g "*.py" -g "*.ts*"` | **0 matches** across all non-agent repo files | Any occurrence of forbidden terms outside historical archival contexts | ⚠️ Legacy occurrences in PRD/TRD/idea.md | ✅ 100% Clean (0 matches) |
| **AC-2** | **"MASTERED" is entirely replaced by "Demonstrated Competence" as the terminal node state** | All project docs, schemas (`SocraticDialogueState`, GraphQL, Pydantic), and frontend state | Regex scan:<br>`rg "MASTERED" -g "*.md" -g "*.py" -g "*.ts*"`<br>and verifying definition string | **0 matches** of `MASTERED`; definition of `Demonstrated Competence` explicitly present in `PRD.md`, `TRD.md`, `architecture.md`, `pedagogical_spec.md` | Any retention of `MASTERED` enum or missing formal definition | ⚠️ Multiple occurrences across specs | ✅ 100% Replaced by `Demonstrated Competence` |
| **AC-3** | **"Skill Vault" is explicitly defined as a "living evidence graph of human capability"** | `idea.md`, `PRD.md`, `TRD.md`, `architecture.md`, `context.md`, `State.md` | Pattern scan:<br>`rg -i "Skill Vault" -g "*.md"` | Every reference to "Skill Vault" is immediately followed by or defined as *"Living evidence graph of human capability"* | "Skill Vault" defined as a static wallet or standalone storage box | ⚠️ Legacy definition present in idea.md Line 5 | ✅ Explicitly defined in all specs |
| **AC-4** | **Documentation explicitly lists the 7 evidence vectors: questioning, application, transfer, explanation, failure, recovery, and time** | `PROJECT.md`, `PRD.md`, `TRD.md`, `architecture.md`, `idea.md`, `docs/pedagogical_spec.md`, `docs/efficacy_study_protocol.md` | Exact vector scan:<br>`rg -i "questioning.*application.*transfer.*explanation.*failure.*recovery.*time" -g "*.md"` | Complete enumeration of all 7 vectors $(v_1, \dots, v_7)$ in architecture, PRD, TRD, and pedagogical specs | Missing any of the 7 vectors or failing to define their mathematical/telemetry mapping | ⚠️ Listed in PROJECT.md; missing in core spec bodies | ✅ Formally integrated into all specifications |
| **AC-5** | **Employer product specs reflect semantic capability queries rather than certificate parsing** | `PRD.md` (§2.2, US-05, F9.1), `TRD.md` (§4.2, §5.1), `architecture.md` (§10, §15), `idea.md` (§3, §4), `Roadmap.md`, `State.md` | Structural audit of employer query schemas, GraphQL definitions, and REST endpoints for natural language capability input, vector filters, and evidence chain output | Complete specification of REST/GraphQL schemas supporting natural language capability queries and 7-vector filtering | Employer API specifies certificate upload/parsing or static boolean skill queries | ⚠️ Specified as static verification API | ✅ Fully redesigned with semantic capability schemas |

---

# Part 4: Downstream Action Plan for Milestone 2 & 3 Workers

To guide Worker subagents during implementation in Milestones 2 and 3:

1. **Worker Task 1 (Core Architecture & Pedagogical Specs - M2)**:
   - Apply terminology replacement in `architecture.md`, `TRD.md`, `PRD.md`, `idea.md`, `docs/pedagogical_spec.md`, `docs/efficacy_study_protocol.md`, `docs/consent_architecture.md`, `docs/math_verification.md`.
   - Embed the complete 7 Evidence Vectors $(v_1 \dots v_7)$ mathematical formulations.
   - Define terminal node state as `Demonstrated Competence`.
   - Embed the redesigned Employer Semantic Capability Query API schemas (REST and GraphQL) in `TRD.md` and `PRD.md`.
2. **Worker Task 2 (Project Governance & State Sync - M3)**:
   - Synchronize `Roadmap.md`, `ToDo.md`, `State.md`, `context.md`, and `validation_report.md`.
   - Update Component Matrices, Milestones, and System Readiness Index.
3. **Worker Task 3 (Frontend & Engine Refinement - M3)**:
   - Update user-facing badge in `src/components/feynman/FeynmanFeedbackCard.tsx` from `'Mastery Level'` to `'Demonstrated Competence'`.
   - Update constant in `src/engines/poti_evaluator.py` to `COMPETENCE_GATE_THRESHOLD = 0.85`.
   - Ensure all 18 unittests continue passing.
