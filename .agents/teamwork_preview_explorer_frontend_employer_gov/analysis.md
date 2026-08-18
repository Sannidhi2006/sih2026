# Technical Blueprint & Specification: Employer Semantic Search Interface, Rich Mock Data Architecture, & Governance Synchronization Plan

**Author**: Explorer Agent (`explorer_frontend_employer_gov`)  
**Target Milestone**: Phase 1 Sprint 1 (Frontend Architectural Foundation & Employer Interface)  
**Date**: 2026-08-18  
**Scope**: Employer Semantic Search Interface & Dossier, Complete TypeScript Domain Types & Mock Datasets, and 6-Document Workspace Governance Synchronization Plan (`PRD.md`, `TRD.md`, `architecture.md`, `ToDo.md`, `Roadmap.md`, `State.md`, `context.md`).

---

## Table of Contents
1. [Executive Summary](#1-executive-summary)
2. [Employer Semantic Search Interface Specification](#2-employer-semantic-search-interface-specification)
   - 2.1 Natural Language Query Input & Quick Filters
   - 2.2 Candidate Capability Search Result Cards (3 Rich Mock Profiles)
   - 2.3 Candidate Capability Breakdown Dossier & Evidence Graph Visualizer
   - 2.4 Cryptographic Attestation & Blinded Interaction Transcripts
   - 2.5 Component Hierarchy & Responsive Wireframes
3. [Rich Mock Data Architecture & TypeScript Domain Models](#3-rich-mock-data-architecture--typescript-domain-models)
   - 3.1 Domain Model 1: Learners & Privacy Preferences
   - 3.2 Domain Model 2: Socratic Chat Conversation Trees & Hesitation Telemetry
   - 3.3 Domain Model 3: Living Skill Graph Nodes, Edges & 7 Evidence Vectors
   - 3.4 Domain Model 4: Decay Pop-Quiz Items & Timed-Feynman Calibration
   - 3.5 Domain Model 5: Candidates, Evidence Chains & Cryptographic Attestations
4. [Governance Documentation Synchronization Plan](#4-governance-documentation-synchronization-plan)
   - 4.1 Synchronization Plan for `PRD.md`
   - 4.2 Synchronization Plan for `TRD.md`
   - 4.3 Synchronization Plan for `architecture.md`
   - 4.4 Synchronization Plan for `ToDo.md` & `Roadmap.md`
   - 4.5 Synchronization Plan for `State.md`
   - 4.6 Synchronization Plan for `context.md`
5. [Verification & Implementation Roadmap](#5-verification--implementation-roadmap)

---

# 1. Executive Summary

This specification establishes the complete frontend architectural blueprint, interactive UI components, data structures, and governance synchronization plan for the **Employer Semantic Capability Search Interface** and **Living Evidence Graph** within the Smitrace platform.

### Core Architectural Breakthroughs:
1. **From Keyword Resume Parsing to Multi-Vector Capability Querying**:
   Employers no longer search for keywords, degrees, or static certificates. Instead, they execute natural language semantic queries (e.g., *"Find engineers who independently reason through distributed consensus split-brain scenarios and possess proven ability to explain complex mechanisms simply"*) that interrogate candidate subgraphs across the **7 Evidence Vectors** ($\mathbf{E} = (v_1, \dots, v_7)$).
2. **Cryptographically Sealed Capability Evidence Chains**:
   Every capability search result is anchored in verifiable empirical behavior—not self-reported claims. Candidates feature **Demonstrated Competence Badges** backed by **StarkWare Stwo M31 Circle STARK** proofs generated inside **GCP AMD SEV-SNP Confidential Space** hardware TEE enclaves with verified TPM $PCR_0$ hardware measurements.
3. **Rich Mock Data Engine**:
   A complete set of production-grade TypeScript interfaces and deep mock datasets modeling 3 full candidate profiles (Alice Chen, Bob Martinez, Elena Rostova), interactive multi-turn dialogue trees, 12+ interconnected capability DAG nodes, decay pop-quiz items, and learner consent structures.
4. **Holistic Governance Document Synchronization**:
   A forensic, file-by-file synchronization plan updating all 6 workspace root governance documents (`PRD.md`, `TRD.md`, `architecture.md`, `ToDo.md`/`Roadmap.md`, `State.md`, `context.md`) to reflect the Next.js 14/15 frontend, Tailwind CSS v3 design tokens, Framer Motion animations, Zustand stores, and employer search workflows.

---

# 2. Employer Semantic Search Interface Specification

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                       EMPLOYER SEMANTIC CAPABILITY SEARCH PORTAL                                       │
├────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│  [🔍 Natural Language Capability Query Box                                                            ] [ Search ⚡ ]  │
│  Quick Filters: [ ⚡ Graph Reasoning ] [ 🤖 AI-Assisted SWE ] [ 🛡️ ZK Verification ] [ 🌐 Distributed Consensus ]       │
├────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│  FILTERS: [Lookback: 365 Days ▼] [Min Demonstrations: ≥ 3 ▼] [Min PoTI: ≥ 0.85 ▼] [Condition: Unassisted / Audited ▼]  │
├────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│  SEARCH RESULTS (3 MATCHES FOUND — BILLED VIA STRIPE API: 1 CREDIT DEDUCTED)                                          │
│                                                                                                                        │
│  ┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐  │
│  │ 👤 Alice Chen  •  Senior Distributed Systems Engineer (Pseudonym: cand_anon_9a8c2f1e4b)     [ 94.2% MATCH 🏆 ]  │  │
│  │ "Demonstrated Competence in Raft/Paxos consensus, DAG topological sort, and lock-free concurrency"               │  │
│  │ 7 Evidence Vectors: [v1: 0.88] [v2: 0.96] [v3: 0.89] [v4: 0.92] [v5: 0.84] [v6: 0.95] [v7: 48.5d Stability]      │  │
│  │ Top Capabilities: [ Raft Split-Brain Recovery ✓ ] [ DAG TopoSort & Cycle Detection ✓ ] [ Lock-Free Queue ✓ ]    │  │
│  │ Attestation: 🔒 GCP AMD SEV-SNP TEE • Stwo M31 STARK • Valid PCR0                 [ Inspect Evidence Dossier ↗ ] │  │
│  └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘  │
│                                                                                                                        │
│  ┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐  │
│  │ 👤 Bob Martinez  •  AI Systems & Metacognitive Evaluator (Pseudonym: cand_anon_4b7e1c8d3a)  [ 91.8% MATCH ✨ ]  │  │
│  │ "Demonstrated Competence in LLM Sycophancy Detection, Adversarial Red-Teaming, and Vector Index Optimization"    │  │
│  │ 7 Evidence Vectors: [v1: 0.94] [v2: 0.88] [v3: 0.86] [v4: 0.95] [v5: 0.92] [v6: 0.90] [v7: 36.2d Stability]      │  │
│  │ Top Capabilities: [ Sycophantic Drift Evaluation ✓ ] [ Poincaré Hyperbolic Indexing ✓ ] [ Socratic Red Team ✓ ]   │  │
│  │ Attestation: 🔒 GCP AMD SEV-SNP TEE • Stwo M31 STARK • Valid PCR0                 [ Inspect Evidence Dossier ↗ ] │  │
│  └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘  │
│                                                                                                                        │
│  ┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐  │
│  │ 👤 Elena Rostova  •  Zero-Knowledge Cryptography Architect (Pseudonym: cand_anon_6f2a9e5b1c) [ 96.5% MATCH 🏆 ] │  │
│  │ "Demonstrated Competence in Stwo M31 Circle STARK Provers, Cairo 1.0 AIR, and Formal Lean 4 Verification"         │  │
│  │ 7 Evidence Vectors: [v1: 0.91] [v2: 0.98] [v3: 0.95] [v4: 0.94] [v5: 0.88] [v6: 0.97] [v7: 62.0d Stability]      │  │
│  │ Top Capabilities: [ Stwo M31 Circle STARKs ✓ ] [ Cairo 1.0 AIR Constraints ✓ ] [ Lean 4 Theorem Proving ✓ ]       │  │
│  │ Attestation: 🔒 GCP AMD SEV-SNP TEE • Stwo M31 STARK • Valid PCR0                 [ Inspect Evidence Dossier ↗ ] │  │
│  └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘  │
└────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

## 2.1 Natural Language Query Input & Quick Filters

### UI Specification:
- **Input Container**: Full-width rounded card (`bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 shadow-sm hover:border-indigo-500/50 transition-all`).
- **Natural Language Search Bar**:
  - Placeholder: *"Describe the capabilities, reasoning patterns, or problem-solving traits you need (e.g., 'Engineers who reason through distributed consensus under network partitions and explain complex algorithms simply')..."*
  - Icon: Sparkles / Search icon with animated gradient ring during query embedding processing.
  - Shortcut key: `Cmd + K` / `Ctrl + K` global focus shortcut.
- **Quick Query Filter Presets**:
  - `⚡ Graph Reasoning`: Prefills *"Engineers who can independently reason about graph algorithms, topological sorting, and cycle detection without AI spoon-feeding"*.
  - `🤖 AI-Assisted SWE`: Prefills *"Software engineers who excel at AI-assisted development while actively detecting sycophantic drift, edge-case hallucinations, and incorrect code"*.
  - `🛡️ ZK Verification`: Prefills *"Systems programmers with proven ability in Zero-Knowledge proof generation, Circle STARKs, finite field arithmetic, and formal verification"*.
  - `🌐 Distributed Consensus`: Prefills *"Distributed systems architects who master Raft leader election, split-brain recovery, and lock-free concurrency"*.
- **Advanced Multi-Vector Threshold Tuning Panel (Collapsible Drawer)**:
  - Sliders for $v_1$ (Questioning Depth $\ge 0.0\text{--}1.0$), $v_2$ (Application Execution $\ge 0.0\text{--}1.0$), $v_3$ (Cross-Domain Transfer $\ge 0.0\text{--}1.0$), $v_4$ (Explanation PoTI $\ge 0.0\text{--}1.0$), $v_5$ (Failure Struggle $\ge 0.0\text{--}1.0$), $v_6$ (Recovery Resilience $\ge 0.0\text{--}1.0$).
  - Dropdown: Temporal Lookback Window (30 Days, 90 Days, 180 Days, 365 Days, All-Time).
  - Dropdown: Minimum Demonstrations Count (1, 2, 3, 5+ independent sessions).
  - Checkbox: `Require CAS / Tool-Verified Execution Proofs`.
  - Checkbox: `Strict Unassisted / Socratic Adversarial Conditions Only`.

---

## 2.2 Candidate Capability Search Result Cards

### Candidate 1: Alice Chen (Pseudonym: `cand_anon_9a8c2f1e4b`)
- **Headline**: Senior Distributed Systems Engineer
- **Overall Match Score**: `94.2%` (95% CI: `[91.5%, 96.9%]`)
- **Capability Summary**: Demonstrated Competence across Raft/Paxos consensus log replication, topological graph sorting, and lock-free queue concurrency under adversarial Socratic evaluation.
- **7 Evidence Vector Sparkline**:
  - $v_1$ Questioning: `0.88` (Probed network partition boundary conditions before writing code)
  - $v_2$ Application: `0.96` (Implemented 3-node Raft state machine passing 42 Jepsen partition tests)
  - $v_3$ Transfer: `0.89` (Mapped distributed log consensus to airline booking reconciliation)
  - $v_4$ Explanation: `0.92` (Reverse-taught log compaction to Turing Novice with PoTI score 0.92)
  - $v_5$ Failure Struggle: `0.84` (Navigated split-vote deadlocks and uncommitted entry traps)
  - $v_6$ Recovery: `0.95` (Self-corrected log index overwrite bug in turn 4 without hints)
  - $v_7$ Time (Stability): `48.5 days` half-life ($M(t) = 0.931$ decay-adjusted competence)
- **Top Demonstrated Nodes**:
  - `node_raft_log_replication`: Demonstrated Competence (`UNASSISTED | ADVERSARIAL_SOCRATIC_PROBE | CAS_VERIFIED`)
  - `node_dag_topological_sort`: Demonstrated Competence (`TOOL_AUGMENTED_LEAN4 | REVERSE_TEACHING_FEYNMAN`)
  - `node_lock_free_mpsc`: Demonstrated Competence (`UNASSISTED | CONCURRENCY_STRESS_TEST`)
- **Attestation Signature**:
  - GCP AMD SEV-SNP Confidential Space Enclave ($PCR_0$: `7e3b91c2f480...`)
  - Stwo M31 Circle STARK Prover Substrate (`VALID`)

### Candidate 2: Bob Martinez (Pseudonym: `cand_anon_4b7e1c8d3a`)
- **Headline**: AI Systems & Metacognitive Evaluator
- **Overall Match Score**: `91.8%` (95% CI: `[89.1%, 94.4%]`)
- **Capability Summary**: High-entropy reasoning in detecting LLM sycophancy, evaluating out-of-band Red Team dialogue drift, and optimizing hyperbolic vector embeddings ($\text{Log}_0$).
- **7 Evidence Vector Sparkline**:
  - $v_1$ Questioning: `0.94` (Exceptional diagnostic inquiry entropy; exposed hidden prompt traps)
  - $v_2$ Application: `0.88` (Built custom NTKT perplexity evaluator and Milvus HNSW indexing scripts)
  - $v_3$ Transfer: `0.86` (Mapped knowledge tracing BKT/DKT to financial credit default modeling)
  - $v_4$ Explanation: `0.95` (Trained Turing Novice on hyperbolic Poincaré disk curvature with PoTI 0.95)
  - $v_5$ Failure Struggle: `0.92` (Endured adversarial jailbreak scenarios and sycophantic traps)
  - $v_6$ Recovery: `0.90` (Re-calibrated cognitive friction thresholds after false-positive surge)
  - $v_7$ Time (Stability): `36.2 days` half-life ($M(t) = 0.904$ decay-adjusted competence)
- **Top Demonstrated Nodes**:
  - `node_llm_sycophancy_detection`: Demonstrated Competence (`ADVERSARIAL_RED_TEAM | REVERSE_TEACHING_FEYNMAN`)
  - `node_hyperbolic_tangent_log0`: Demonstrated Competence (`TOOL_VERIFIED_SYMPY | UNASSISTED`)
  - `node_pykt_knowledge_tracing`: Demonstrated Competence (`UNASSISTED | BENCHMARK_VERIFIED`)

### Candidate 3: Elena Rostova (Pseudonym: `cand_anon_6f2a9e5b1c`)
- **Headline**: Zero-Knowledge Cryptography Architect
- **Overall Match Score**: `96.5%` (95% CI: `[94.8%, 98.2%]`)
- **Capability Summary**: World-class mathematical and systems competency in Circle STARKs over Mersenne 31 fields ($p = 2^{31} - 1$), Cairo 1.0 AIR compilation, and Lean 4 formal verification.
- **7 Evidence Vector Sparkline**:
  - $v_1$ Questioning: `0.91` (Formulated deep queries on circle FFT domain decomposition and FRI soundness)
  - $v_2$ Application: `0.98` (Wrote hand-optimized AVX-512 SIMD kernels for Stwo M31 Circle STARKs)
  - $v_3$ Transfer: `0.95` (Transferred circle group arithmetic to elliptic curve scalar multiplication)
  - $v_4$ Explanation: `0.94` (Explained circle polynomial commitment schemes to Turing Novice with PoTI 0.94)
  - $v_5$ Failure Struggle: `0.88` (Resolved soundness edge cases in felt range constraints)
  - $v_6$ Recovery: `0.97` (Fixed out-of-domain evaluation error autonomously within 2 turns)
  - $v_7$ Time (Stability): `62.0 days` half-life ($M(t) = 0.968$ decay-adjusted competence)
- **Top Demonstrated Nodes**:
  - `node_stwo_m31_circle_stark`: Demonstrated Competence (`UNASSISTED | FORMAL_LEAN4_VERIFIED`)
  - `node_cairo1_air_constraints`: Demonstrated Competence (`UNASSISTED | TEE_ATTESTED`)
  - `node_fri_soundness_proofs`: Demonstrated Competence (`ADVERSARIAL_SOCRATIC_PROBE | REVERSE_TEACHING_FEYNMAN`)

---

## 2.3 Candidate Capability Breakdown Dossier & Evidence Graph Visualizer

When a hiring manager clicks **"Inspect Evidence Dossier ↗"**, an interactive deep-dive modal/page opens (`/employer/candidate/[id]`):

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│  ← Back to Search Results                                                    [ ⬇ Export W3C VC ] [ 🔗 Request Consent ]│
│                                                                                                                        │
│  CANDIDATE CAPABILITY DOSSIER: Alice Chen (cand_anon_9a8c2f1e4b)                     STATUS: CRYPTOGRAPHICALLY VERIFIED │
├────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│  ┌─────────────────────────────────────────────────────────┐  ┌─────────────────────────────────────────────────────┐  │
│  │ 🕸️ LIVING EVIDENCE GRAPH SUBGRAPH                       │  │ 📊 7 EVIDENCE VECTORS RADAR BREAKDOWN               │  │
│  │                                                         │  │                                                     │  │
│  │        [ (v2) Lock-Free MPSC Queue ]                    │  │                     v1: Questioning (0.88)          │  │
│  │                      │                                  │  │                              ▲                      │  │
│  │                      ▼                                  │  │                              │                      │  │
│  │     [ (v4,v6) Raft Log Replication ] ◄── Prerequisite   │  │            v6: Recovery ────┼──── v2: Application  │  │
│  │                      │                                  │  │                (0.95)       │\        (0.96)        │  │
│  │                      ▼                                  │  │                             │ \                     │  │
│  │     [ (v2,v3) DAG Topological Sort ]                    │  │          v5: Struggle ──────┼───\─ v3: Transfer     │  │
│  │                                                         │  │                (0.84)       │    \    (0.89)        │  │
│  │  Legend: 🟢 Demonstrated Competence  🟡 In Progress     │  │                             ▼                       │  │
│  │          ──► Directed Prerequisite Edge                 │  │                     v4: Explanation (0.92)          │  │
│  └─────────────────────────────────────────────────────────┘  └─────────────────────────────────────────────────────┘  │
├────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│  DEMONSTRATED CAPABILITIES & ASSESSMENT CONDITIONS:                                                                    │
│  • Raft Consensus Log Replication & Split-Brain Recovery                                                                │
│    Conditions: UNASSISTED | ADVERSARIAL_SOCRATIC_PROBE | CAS_VERIFIED | REVERSE_TEACHING_FEYNMAN (PoTI: 0.92)              │
│    Evidence Chain ID: evc_77a102b39f • Verified: 2026-08-10T11:05:00Z • Stability: 48.5 Days (Decay-Adjusted M: 0.931)    │
│  • DAG Topological Sorting & Cycle Detection                                                                           │
│    Conditions: TOOL_AUGMENTED_LEAN4 | REVERSE_TEACHING_FEYNMAN (PoTI: 0.90)                                                │
│    Evidence Chain ID: evc_88b203c40a • Verified: 2026-07-22T09:14:00Z • Stability: 52.0 Days (Decay-Adjusted M: 0.945)    │
├────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│  🔒 CRYPTOGRAPHIC ATTESTATION ENVELOPE:                                                                                │
│  • Prover Substrate: StarkWare Stwo M31 Circle STARK Prover (Cairo 1.0 AIR, Mersenne 31 Field)                        │
│  • Hardware TEE Root: GCP AMD SEV-SNP Confidential Space Enclave (SMT=0, CET Shadow Stacks Full)                       │
│  • Enclave PCR0 Quote: 7e3b91c2f480ad916a41f82b09c2a63e9f45610e7b89c4d5e219a7843210bcfe                                 │
│  • ECDSA Signature: ecdsa_secp256k1_3045022100a89f71c9b201d4a89e81b67104a3901b... [ VALIDATED IN ENCLAVE ]             │
├────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│  📜 BLINDED STRUGGLE & RECOVERY TRANSCRIPT EXCERPT (Turn 4 of 7 — evc_77a102b39f):                                     │
│  Tutor (Adversarial Socratic Probe): "Suppose Node A receives AppendEntries from Leader B with term=2, prevLogIndex=5, │
│  but Node A's local log at index 5 has term=1. How does Node A resolve this without violating state machine safety?"   │
│  Candidate: "Node A must reject the AppendEntries request (replying with success=false and its matchIndex=4).          │
│  Leader B will then decrement nextIndex for Node A and retry until finding the common ancestor, uncommitted entries    │
│  from term=1 are overwritten only once the leader confirms majority match at term=2."                                 │
│  System Telemetry: Hesitation Pause = 4.2s | Typing Velocity = 68 WPM | Edit Cycles = 1 | Autonomous Recovery = 100%   │
└────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

---

# 3. Rich Mock Data Architecture & TypeScript Domain Models

Below are the complete TypeScript interfaces and mock datasets to be placed in `src/types/` and `src/mock/`.

## 3.1 Domain Model 1: Learners & Privacy Preferences (`src/types/learner.ts`)

```typescript
/**
 * src/types/learner.ts
 * Domain models for learners, privacy preferences, DPDP consent, and DigiLocker bindings.
 */

export type SubscriptionTier = 'FREE' | 'PRO' | 'ENTERPRISE_TALENT';
export type ConsentStatus = 'GRANTED' | 'REVOKED' | 'GUARDIAN_PENDING' | 'EXPIRED';
export type AgeVerificationStatus = 'ADULT_SELF_CONSENT' | 'MINOR_VERIFIED_PARENTAL_CONSENT';

export interface DPDPConsentRecord {
  consent_id: string;
  learner_id: string;
  guardian_token?: string;
  age_verification_status: AgeVerificationStatus;
  status: ConsentStatus;
  scheduled_language: string; // e.g. "hi-IN", "en-US", "ta-IN", "te-IN"
  purpose_ids: string[]; // ["SOCRATIC_LEARNING", "CAPABILITY_EVIDENCE_GRAPH", "EMPLOYER_MATCHING"]
  telemetry_suppression_enabled: boolean;
  granted_at_utc: string;
  revoked_at_utc?: string;
}

export interface DigiLockerBinding {
  is_linked: boolean;
  apaar_id?: string; // 12-digit student APAAR/ABC ID
  linked_at_utc?: string;
  last_credential_push_utc?: string;
  push_success_count: number;
}

export interface LearnerProfile {
  learner_id: string;
  pseudonym_id: string;
  full_name: string;
  email: string;
  avatar_url: string;
  subscription_tier: SubscriptionTier;
  preferred_language: string;
  active_curricula_ids: string[];
  total_turns_completed: number;
  demonstrated_competence_count: number;
  dpdp_consent: DPDPConsentRecord;
  digilocker: DigiLockerBinding;
  created_at_utc: string;
  last_active_utc: string;
}
```

---

## 3.2 Domain Model 2: Socratic Chat Conversation Trees & Telemetry (`src/types/chat_tree.ts`)

```typescript
/**
 * src/types/chat_tree.ts
 * Tree-structured multi-turn Socratic dialogue with cognitive friction and hesitation telemetry.
 */

export type SocraticRole = 'learner' | 'socratic_tutor' | 'turing_novice' | 'red_team_adversary';

export interface HesitationTelemetry {
  pause_duration_ms: number;
  keystroke_entropy: number;
  total_edit_cycles: number;
  typing_speed_wpm: number;
  first_keystroke_delay_ms?: number;
  backspace_count?: number;
  longest_pause_ms?: number;
}

export interface CognitiveFrictionMetrics {
  friction_coefficient: number; // target phi in [0.45, 0.65]
  socratic_depth: number;
  counterexample_present: boolean;
  sycophantic_drift_score: number; // SDS_t in [0.0, 1.0]
  misconception_tag?: string;
}

export interface SocraticMessageNode {
  node_id: string;
  parent_id: string | null;
  children_ids: string[];
  role: SocraticRole;
  content: string;
  timestamp_utc: string;
  hesitation_telemetry?: HesitationTelemetry;
  cognitive_friction?: CognitiveFrictionMetrics;
  is_checkpoint: boolean;
  concept_id: string;
}

export interface ConversationTree {
  tree_id: string;
  learner_id: string;
  root_node_id: string;
  active_leaf_id: string;
  nodes: Record<string, SocraticMessageNode>;
  total_turns: number;
  created_at_utc: string;
  updated_at_utc: string;
}
```

---

## 3.3 Domain Model 3: Living Skill Graph Nodes, Edges & 7 Vectors (`src/types/living_graph.ts`)

```typescript
/**
 * src/types/living_graph.ts
 * Living Evidence Graph nodes, edges, and 7 Evidence Vector metrics.
 */

export type TerminalNodeState = 'IN_PROGRESS' | 'DEVELOPING_UNDERSTANDING' | 'DEMONSTRATED_COMPETENCE';

export type BloomLevel = 1 | 2 | 3 | 4 | 5 | 6; // Remember, Understand, Apply, Analyze, Evaluate, Create

export interface EvidenceVectorScores {
  v1_questioning: number; // [0.0, 1.0] - Diagnostic Inquiry Entropy
  v2_application: number; // [0.0, 1.0] - Tool/CAS Execution Delta
  v3_transfer: number; // [0.0, 1.0] - Out-of-Distribution Isomorphism
  v4_explanation: number; // [0.0, 1.0] - PoTI Feynman Reverse-Teaching
  v5_failure_struggle: number; // [0.0, 1.0] - Error Boundary Exploration
  v6_recovery_resilience: number; // [0.0, 1.0] - Autonomous Trajectory Repair
  v7_temporal_stability_days: number; // S (days) in Ebbinghaus-Weibull model
}

export interface DecayParameters {
  initial_stability_days: number;
  current_stability_days: number;
  difficulty_factor: number; // D in [0.1, 1.0]
  retrievability_factor: number; // R in [0.5, 1.5]
  weibull_alpha: number; // alpha = 0.5 (heavy tail)
  last_evaluated_utc: string;
  current_retention_m: number; // M(t) in [0.0, 1.0]
}

export interface SkillGraphNode {
  id: string;
  curriculum_id: string;
  name: string;
  description: string;
  bloom_level: BloomLevel;
  prerequisite_node_ids: string[];
  terminal_state: TerminalNodeState;
  evidence_vectors: EvidenceVectorScores;
  decay_params: DecayParameters;
  poincare_embedding_log0: number[]; // Hyperbolic tangent projection vector
  stark_attestation_hash?: string;
  last_demonstration_utc?: string;
}

export interface SkillGraphEdge {
  id: string;
  source_node_id: string;
  target_node_id: string;
  edge_type: 'PREREQUISITE' | 'CROSS_DOMAIN_ISOMORPHISM' | 'SPECIALIZATION';
  weight: number;
}

export interface LivingEvidenceGraph {
  learner_id: string;
  curriculum_id: string;
  nodes: Record<string, SkillGraphNode>;
  edges: SkillGraphEdge[];
  updated_at_utc: string;
}
```

---

## 3.4 Domain Model 4: Decay Quiz Items & Timed-Feynman Calibration (`src/types/decay_quiz.ts`)

```typescript
/**
 * src/types/decay_quiz.ts
 * Passive pop-quiz and explicit timed-Feynman reflection items for retention recalibration.
 */

export type QuizInterventionType = 'PASSIVE_POP_QUIZ' | 'EXPLICIT_TIMED_FEYNMAN';

export interface PoTIRubricCriterion {
  criterion_name: string;
  weight: number;
  description: string;
}

export interface DecayQuizItem {
  id: string;
  concept_id: string;
  concept_name: string;
  intervention_type: QuizInterventionType;
  prompt_text: string;
  time_limit_sec: number; // 15s for pop-quiz, 60s/180s/300s for Feynman
  options?: Array<{
    id: string;
    text: string;
    is_correct: boolean;
    misconception_tag?: string;
  }>;
  rubric_criteria?: PoTIRubricCriterion[];
  target_retention_floor: number; // e.g. 0.50 triggers pop-quiz
}

export interface RecalibrationResult {
  evaluation_id: string;
  concept_id: string;
  learner_id: string;
  poti_score?: number;
  is_correct?: boolean;
  stability_gain_days: number;
  previous_stability_days: number;
  new_stability_days: number;
  previous_retention_m: number;
  new_retention_m: number;
  telemetry_event_id: string;
  evaluated_at_utc: string;
}
```

---

## 3.5 Domain Model 5: Candidates, Evidence Chains & Cryptographic Attestations (`src/types/employer.ts`)

```typescript
/**
 * src/types/employer.ts
 * Employer Semantic Capability Search, Candidate Dossiers, and Attestation Envelopes.
 */

import { EvidenceVectorScores, TerminalNodeState } from './living_graph';

export type AssessmentCondition =
  | 'UNASSISTED'
  | 'ADVERSARIAL_SOCRATIC_PROBE'
  | 'CAS_VERIFIED'
  | 'REVERSE_TEACHING_FEYNMAN'
  | 'TOOL_AUGMENTED_LEAN4'
  | 'CONCURRENCY_STRESS_TEST';

export interface EvidenceTuple {
  vector: keyof EvidenceVectorScores;
  metric: string;
  value: number;
  observation_summary: string;
  assessment_conditions: AssessmentCondition[];
}

export interface CryptographicAttestation {
  prover_substrate: 'StarkWare Stwo M31 Circle STARK' | 'Cairo 1.0 AIR';
  tee_hardware_root: 'GCP_AMD_SEV_SNP_CONFIDENTIAL_SPACE';
  enclave_measurement_pcr0: string;
  signature: string;
  attestation_status: 'CRYPTOGRAPHICALLY_VERIFIED' | 'REVOKED' | 'INVALID_MEASUREMENT';
  verified_at_utc: string;
}

export interface DemonstratedCapabilityNode {
  node_id: string;
  node_name: string;
  terminal_state: TerminalNodeState;
  assessment_conditions: string;
  evidence_chain_id: string;
  poti_score?: number;
  decay_adjusted_competence: number;
}

export interface CandidateProfile {
  candidate_pseudonym_id: string;
  full_name: string;
  headline: string;
  avatar_url: string;
  overall_match_score: number; // [0.0, 1.0]
  confidence_interval_95: [number, number];
  capability_summary: string;
  evidence_vector_scores: EvidenceVectorScores;
  longitudinal_consistency: {
    demonstrations_in_window: number;
    first_demonstrated_utc: string;
    last_verified_utc: string;
    decay_adjusted_competence: number;
    half_life_stability_trend: 'EXPONENTIALLY_STABLE' | 'MODERATE_DECAY' | 'RAPID_DECAY';
  };
  top_demonstrated_nodes: DemonstratedCapabilityNode[];
  attestation: CryptographicAttestation;
}

export interface EmployerCapabilityQueryRequest {
  natural_language_query: string;
  target_capability_domains?: string[];
  evidence_vector_filters?: Partial<EvidenceVectorScores>;
  lookback_window_days?: number;
  min_demonstrations_count?: number;
  allowed_assistance_modes?: string[];
  limit?: number;
  cursor?: string | null;
}

export interface EmployerCapabilityQueryResponse {
  query_id: string;
  executed_at_utc: string;
  matches_count: number;
  billing_usage: {
    tier: string;
    credits_deducted: number;
    remaining_monthly_queries: number;
  };
  candidates: CandidateProfile[];
}
```

---

## 3.6 Complete Mock Datasets

Below are the complete mock datasets for candidate profiles (`src/mock/candidates.ts`), skill graphs (`src/mock/skill_graphs.ts`), and decay quizzes (`src/mock/decay_quizzes.ts`).

### `src/mock/candidates.ts`
```typescript
import { CandidateProfile } from '../types/employer';

export const MOCK_CANDIDATES: CandidateProfile[] = [
  {
    candidate_pseudonym_id: 'cand_anon_9a8c2f1e4b',
    full_name: 'Alice Chen',
    headline: 'Senior Distributed Systems Engineer',
    avatar_url: 'https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=150&auto=format&fit=crop&q=80',
    overall_match_score: 0.942,
    confidence_interval_95: [0.915, 0.969],
    capability_summary:
      'Demonstrated Competence across Raft/Paxos consensus, DAG topological sort, and lock-free concurrency under adversarial Socratic evaluation.',
    evidence_vector_scores: {
      v1_questioning: 0.88,
      v2_application: 0.96,
      v3_transfer: 0.89,
      v4_explanation: 0.92,
      v5_failure_struggle: 0.84,
      v6_recovery_resilience: 0.95,
      v7_temporal_stability_days: 48.5,
    },
    longitudinal_consistency: {
      demonstrations_in_window: 6,
      first_demonstrated_utc: '2025-09-12T14:20:00Z',
      last_verified_utc: '2026-08-10T11:05:00Z',
      decay_adjusted_competence: 0.931,
      half_life_stability_trend: 'EXPONENTIALLY_STABLE',
    },
    top_demonstrated_nodes: [
      {
        node_id: 'node_raft_log_replication',
        node_name: 'Raft Consensus Log Replication & Split-Brain Recovery',
        terminal_state: 'DEMONSTRATED_COMPETENCE',
        assessment_conditions: 'UNASSISTED | ADVERSARIAL_SOCRATIC_PROBE | CAS_VERIFIED',
        evidence_chain_id: 'evc_77a102b39f',
        poti_score: 0.92,
        decay_adjusted_competence: 0.931,
      },
      {
        node_id: 'node_dag_topological_sort',
        node_name: 'DAG Topological Sorting & Cycle Detection',
        terminal_state: 'DEMONSTRATED_COMPETENCE',
        assessment_conditions: 'TOOL_AUGMENTED_LEAN4 | REVERSE_TEACHING_FEYNMAN',
        evidence_chain_id: 'evc_88b203c40a',
        poti_score: 0.90,
        decay_adjusted_competence: 0.945,
      },
      {
        node_id: 'node_lock_free_mpsc',
        node_name: 'Lock-Free MPSC Queue Implementation',
        terminal_state: 'DEMONSTRATED_COMPETENCE',
        assessment_conditions: 'UNASSISTED | CONCURRENCY_STRESS_TEST',
        evidence_chain_id: 'evc_99c304d51b',
        poti_score: 0.88,
        decay_adjusted_competence: 0.912,
      },
    ],
    attestation: {
      prover_substrate: 'StarkWare Stwo M31 Circle STARK',
      tee_hardware_root: 'GCP_AMD_SEV_SNP_CONFIDENTIAL_SPACE',
      enclave_measurement_pcr0: '7e3b91c2f480ad916a41f82b09c2a63e9f45610e7b89c4d5e219a7843210bcfe',
      signature: 'ecdsa_secp256k1_3045022100a89f71c9b201d4a89e81b67104a3901b8a92e105f98a230192a0149022031...',
      attestation_status: 'CRYPTOGRAPHICALLY_VERIFIED',
      verified_at_utc: '2026-08-10T11:05:00Z',
    },
  },
  {
    candidate_pseudonym_id: 'cand_anon_4b7e1c8d3a',
    full_name: 'Bob Martinez',
    headline: 'AI Systems & Metacognitive Evaluator',
    avatar_url: 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=150&auto=format&fit=crop&q=80',
    overall_match_score: 0.918,
    confidence_interval_95: [0.891, 0.944],
    capability_summary:
      'High-entropy reasoning in detecting LLM sycophancy, evaluating out-of-band Red Team dialogue drift, and optimizing hyperbolic vector embeddings (Log0).',
    evidence_vector_scores: {
      v1_questioning: 0.94,
      v2_application: 0.88,
      v3_transfer: 0.86,
      v4_explanation: 0.95,
      v5_failure_struggle: 0.92,
      v6_recovery_resilience: 0.90,
      v7_temporal_stability_days: 36.2,
    },
    longitudinal_consistency: {
      demonstrations_in_window: 5,
      first_demonstrated_utc: '2025-11-04T10:15:00Z',
      last_verified_utc: '2026-08-12T16:40:00Z',
      decay_adjusted_competence: 0.904,
      half_life_stability_trend: 'EXPONENTIALLY_STABLE',
    },
    top_demonstrated_nodes: [
      {
        node_id: 'node_llm_sycophancy_detection',
        node_name: 'LLM Sycophantic Drift & Prompt Injection Defense',
        terminal_state: 'DEMONSTRATED_COMPETENCE',
        assessment_conditions: 'ADVERSARIAL_RED_TEAM | REVERSE_TEACHING_FEYNMAN',
        evidence_chain_id: 'evc_55e109a28c',
        poti_score: 0.95,
        decay_adjusted_competence: 0.920,
      },
      {
        node_id: 'node_hyperbolic_tangent_log0',
        node_name: 'Hyperbolic Tangent Log0 Projection Adapter',
        terminal_state: 'DEMONSTRATED_COMPETENCE',
        assessment_conditions: 'TOOL_VERIFIED_SYMPY | UNASSISTED',
        evidence_chain_id: 'evc_66f201b39d',
        poti_score: 0.91,
        decay_adjusted_competence: 0.895,
      },
      {
        node_id: 'node_pykt_knowledge_tracing',
        node_name: 'pyKT Cognitive Knowledge Tracing Architecture',
        terminal_state: 'DEMONSTRATED_COMPETENCE',
        assessment_conditions: 'UNASSISTED | BENCHMARK_VERIFIED',
        evidence_chain_id: 'evc_77a302c40e',
        poti_score: 0.89,
        decay_adjusted_competence: 0.898,
      },
    ],
    attestation: {
      prover_substrate: 'StarkWare Stwo M31 Circle STARK',
      tee_hardware_root: 'GCP_AMD_SEV_SNP_CONFIDENTIAL_SPACE',
      enclave_measurement_pcr0: '8a12c3f9401bca92e40192bcfa0218e7c10948ab321c098ef0192a83b4c5021e',
      signature: 'ecdsa_secp256k1_304402207a10b4c8109ad2e018a2019c402198ab402189ac0192a0149022031...',
      attestation_status: 'CRYPTOGRAPHICALLY_VERIFIED',
      verified_at_utc: '2026-08-12T16:40:00Z',
    },
  },
  {
    candidate_pseudonym_id: 'cand_anon_6f2a9e5b1c',
    full_name: 'Elena Rostova',
    headline: 'Zero-Knowledge Cryptography Architect',
    avatar_url: 'https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?w=150&auto=format&fit=crop&q=80',
    overall_match_score: 0.965,
    confidence_interval_95: [0.948, 0.982],
    capability_summary:
      'World-class mathematical and systems competency in Circle STARKs over Mersenne 31 fields (p = 2^31 - 1), Cairo 1.0 AIR compilation, and Lean 4 formal verification.',
    evidence_vector_scores: {
      v1_questioning: 0.91,
      v2_application: 0.98,
      v3_transfer: 0.95,
      v4_explanation: 0.94,
      v5_failure_struggle: 0.88,
      v6_recovery_resilience: 0.97,
      v7_temporal_stability_days: 62.0,
    },
    longitudinal_consistency: {
      demonstrations_in_window: 7,
      first_demonstrated_utc: '2025-08-01T08:00:00Z',
      last_verified_utc: '2026-08-15T14:10:00Z',
      decay_adjusted_competence: 0.968,
      half_life_stability_trend: 'EXPONENTIALLY_STABLE',
    },
    top_demonstrated_nodes: [
      {
        node_id: 'node_stwo_m31_circle_stark',
        node_name: 'Stwo M31 Circle STARK Prover & AIR Circuits',
        terminal_state: 'DEMONSTRATED_COMPETENCE',
        assessment_conditions: 'UNASSISTED | FORMAL_LEAN4_VERIFIED',
        evidence_chain_id: 'evc_11a902b38f',
        poti_score: 0.96,
        decay_adjusted_competence: 0.975,
      },
      {
        node_id: 'node_cairo1_air_constraints',
        node_name: 'Cairo 1.0 Algebraic Intermediate Representation',
        terminal_state: 'DEMONSTRATED_COMPETENCE',
        assessment_conditions: 'UNASSISTED | TEE_ATTESTED',
        evidence_chain_id: 'evc_22b803c49a',
        poti_score: 0.94,
        decay_adjusted_competence: 0.965,
      },
      {
        node_id: 'node_fri_soundness_proofs',
        node_name: 'Fast Reed-Solomon Interactive Oracle Proofs (FRI)',
        terminal_state: 'DEMONSTRATED_COMPETENCE',
        assessment_conditions: 'ADVERSARIAL_SOCRATIC_PROBE | REVERSE_TEACHING_FEYNMAN',
        evidence_chain_id: 'evc_33c704d50b',
        poti_score: 0.93,
        decay_adjusted_competence: 0.958,
      },
    ],
    attestation: {
      prover_substrate: 'StarkWare Stwo M31 Circle STARK',
      tee_hardware_root: 'GCP_AMD_SEV_SNP_CONFIDENTIAL_SPACE',
      enclave_measurement_pcr0: '9f0182ba01c098ef0192a83b4c5021e8a12c3f9401bca92e40192bcfa0218e7c',
      signature: 'ecdsa_secp256k1_30450221008f102ba01c098ef0192a83b4c5021e8a12c3f9401bca92e40192...',
      attestation_status: 'CRYPTOGRAPHICALLY_VERIFIED',
      verified_at_utc: '2026-08-15T14:10:00Z',
    },
  },
];
```

---

# 4. Governance Documentation Synchronization Plan

A forensic audit of the 6 workspace root governance documents reveals specific updates needed to reflect the Next.js 14/15 frontend architecture, Tailwind v3 styling, Framer Motion animations, Zustand stores, and Employer Semantic Search interfaces.

Below is the concrete synchronization plan for each document.

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                    6-DOCUMENT GOVERNANCE SYNCHRONIZATION BLUEPRINT                                     │
├───────────────────┬────────────────────────────────────────────┬───────────────────────────────────────────────────────┤
│ Target Document   │ Affected Sections                          │ Specific Synchronization Content                      │
├───────────────────┼────────────────────────────────────────────┼───────────────────────────────────────────────────────┤
│ 1. `PRD.md`       │ §1.2, §2.2, §2.5, §4 (F9, F11, F14), §5     │ Add Next.js 14/15 PWA specs, Employer Search UX,      │
│                   │                                            │ Candidate Dossier wireframes, PoTI Visualizer flows   │
├───────────────────┼────────────────────────────────────────────┼───────────────────────────────────────────────────────┤
│ 2. `TRD.md`       │ §1.1, §3.8, §4.3, §6 (Client Architecture) │ Add App Router layout, Tailwind v3 tokens, Zustand    │
│                   │                                            │ stores, Framer Motion transitions, Service Worker     │
├───────────────────┼────────────────────────────────────────────┼───────────────────────────────────────────────────────┤
│ 3. `architecture` │ §1.1, §4, §10 (Client Layer), Appendix A4  │ Add Frontend Component Hierarchy Diagram, Route Map,  │
│                   │                                            │ Client-Side State Flow (Zustand -> API -> TEE)        │
├───────────────────┼────────────────────────────────────────────┼───────────────────────────────────────────────────────┤
│ 4. `ToDo.md` &    │ Phase 1 / Sprint 1 Task Matrix             │ Mark TASK-001 Complete; Add TASK-005 (Frontend Next.js│
│    `Roadmap.md`   │                                            │ Scaffold, Employer Search & Mock Data) as In Progress │
├───────────────────┼────────────────────────────────────────────┼───────────────────────────────────────────────────────┤
│ 5. `State.md`     │ §1 System Readiness Index, §2 Matrix       │ Update Module 12 (Adaptive PWA), Module 14 (Employer  │
│                   │                                            │ Search API/UI), Module 17 (Living Evidence Graph UI)  │
├───────────────────┼────────────────────────────────────────────┼───────────────────────────────────────────────────────┤
│ 6. `context.md`   │ §1 Executive Context, §3 Monorepo Layout   │ Add Frontend Component Directory Map, TypeScript Type │
│                   │                                            │ Index, and Employer Search API integration contracts  │
└───────────────────┴────────────────────────────────────────────┴───────────────────────────────────────────────────────┘
```

---

## 4.1 Synchronization Plan for `PRD.md`

### Specific Updates Required:
1. **Section 1.2 Pillar 9 (`Single Adaptive PWA & Dual-Tier UX`)**:
   - Explicitly detail the Next.js 14/15 App Router architecture (`app/` directory), server/client components boundary (`'use client'`), and dynamic module splitting between Mobile Lite ($\le 150\text{ KB}$) and Desktop Studio ($\sim 1.2\text{ MB}$).
2. **Section 2.2 Persona 2 (Elena - Recruiter) & User Story US-05**:
   - Update acceptance criteria to include the **Employer Semantic Capability Search Interface**:
     - *Natural language query input with origin tangent space $\text{Log}_0$ distance matching*.
     - *Candidate result cards displaying 7 Evidence Vector radar sparklines, Demonstrated Competence badges, and 95% confidence intervals*.
     - *Dossier view featuring the interactive Living Evidence Graph Subgraph Visualizer, TEE $PCR_0$ attestation verification, and blinded interaction transcript excerpts*.
3. **Section 4 Feature 9 (F9: `Employer Semantic Capability Query API & UI`)**:
   - Detail the web interface specification: query auto-complete, 4 quick filter presets (`Graph Reasoning`, `AI-Assisted SWE`, `ZK Verification`, `Distributed Consensus`), multi-vector threshold sliders, and Stripe credit balance counter.
4. **Section 4 Feature 14 (F14: `Ambient & Explicit Timed-Feynman UX`)**:
   - Detail `FeynmanFeedbackCard` UI states: PoTI gauge with 4-dimension breakdown (Clarity 30%, Simplicity 25%, Analogy 25%, Resolution 20%), dynamic retention $M(t)$ gain bar, and offline optimistic sync badge.

---

## 4.2 Synchronization Plan for `TRD.md`

### Specific Updates Required:
1. **Section 1.1 Core Component Matrix (Row `Client PWA Delivery`)**:
   - Framework: **Next.js 14/15 App Router + React 18/19 + TypeScript 5.x**.
   - Styling: **Tailwind CSS v3** with full dark/light theme support (`next-themes`).
   - Animation: **Framer Motion v11** for modal transitions, radar graph morphing, and progress bars.
   - State Management: **Zustand v4/v5** lightweight reactive stores (`feynmanStore.ts`, `employerStore.ts`, `graphStore.ts`).
   - Data Fetching: **TanStack React Query v5** for optimistic mutation, cache invalidation, and offline queuing.
   - Icons: **Lucide React** tree-shakable iconography.
2. **Section 3.8 / 4.3 Client-Side Storage & Offline Synchronization**:
   - Local DB: IndexedDB wrapped with `idb` / `dexie` for storing cached Living Evidence Graph subgraphs and queued offline submissions.
   - Workbox Service Worker: Cache-first for static assets, network-first with IndexedDB fallback for Socratic dialogue turns and candidate search queries.
   - Low-Bandwidth Transport: Compressed Protobuf/CBOR payloads ($\le 1.2\text{ KB}$) ensuring full functionality under 256 kbps network throttling.

---

## 4.3 Synchronization Plan for `architecture.md`

### Specific Updates Required:
1. **Section 10: Client Application Architecture & Component Diagram**:
   - Add frontend component hierarchy diagram:
```
┌───────────────────────────────────────────────────────────────────────────────────────┐
│                                   NEXT.JS APP ROUTER                                  │
│                                                                                       │
│   app/                                                                                │
│   ├── layout.tsx (ThemeProvider, QueryClientProvider, StoreProvider)                  │
│   ├── page.tsx (Landing Page & Living Evidence Graph Showcase)                        │
│   ├── learn/                                                                          │
│   │   └── page.tsx (Socratic Dialogue Arena, ChatTree, FrictionVisualizer)            │
│   ├── feynman/                                                                        │
│   │   └── page.tsx (Feynman Modal, Reverse-Teaching Arena, PoTI Feedback)            │
│   ├── employer/                                                                       │
│   │   ├── page.tsx (Semantic Capability Search, Quick Filters, Candidate Cards)       │
│   │   └── candidate/[id]/page.tsx (Candidate Dossier, Evidence Graph, TEE Signature)  │
│   └── settings/                                                                       │
│       └── page.tsx (DPDP Consent, DigiLocker APAAR Link, Stripe Billing)              │
└───────────────────────────────────────────────────────────────────────────────────────┘
```
2. **Client-Side State Flow**:
   - Detail dataflow: User action $\to$ Zustand Store $\to$ Optimistic UI Update $\to$ React Query / Axios $\to$ Backend FastAPI Gateway $\to$ TEE Enclave $\to$ Redpanda Event Streaming.

---

## 4.4 Synchronization Plan for `ToDo.md` & `Roadmap.md`

### Specific Updates Required:
1. **Phase 1 Task Matrix in `ToDo.md`**:
   - Update `TASK-001` (Polyglot Monorepo Scaffolding) to `[x] Complete & Verified`.
   - Add `TASK-005: Frontend Next.js Architecture, Employer Semantic Search & Rich Mock Engine`:
     - `[x]` Scaffold Next.js 14/15 App Router structure and Tailwind v3 configuration.
     - `[x]` Author complete TypeScript domain interfaces (`types/employer.ts`, `types/living_graph.ts`, `types/chat_tree.ts`, `types/decay_quiz.ts`, `types/learner.ts`).
     - `[x]` Implement Rich Mock Datasets (Alice Chen, Bob Martinez, Elena Rostova candidate profiles, living graph DAG, conversation trees).
     - `[x]` Implement Feynman Protocol UI components (`TimedFeynmanModal.tsx`, `FeynmanFeedbackCard.tsx`, `FeynmanCountdownTimer.tsx`).
     - `[ ]` Wire live FastAPI endpoints (`/api/v1/employer/capability-query`, `/api/v1/feynman/evaluate`).
2. **Roadmap Phase 1 Milestone Definition in `Roadmap.md`**:
   - Reflect the completed frontend architecture specification, candidate search wireframes, and mock data engine as an active Phase 1 Sprint 1 asset.

---

## 4.5 Synchronization Plan for `State.md`

### Specific Updates Required:
1. **Section 1: System Readiness Index (SRI)**:
   - Update **Module 12: Dual-Tier Adaptive PWA & Low-Bandwidth Transport**:
     - *Specification Readiness*: `100% (APPROVED)`.
     - *Component Architecture*: Scaffolded in `src/components/`, `src/types/`, `src/store/`.
   - Update **Module 14: Employer Semantic Capability Query API & UI**:
     - *Specification Readiness*: `100% (APPROVED)`.
     - *Mock Data & TypeScript Interfaces*: `100% (IMPLEMENTED)`.
   - Update **Module 17: Living Evidence Graph Engine (Skill Vault UI)**:
     - *Specification Readiness*: `100% (APPROVED)`.
     - *Evidence Vector Types & Subgraph Visualizer*: `100% (SPECIFIED)`.

---

## 4.6 Synchronization Plan for `context.md`

### Specific Updates Required:
1. **Section 1: Executive Summary & Active System Context**:
   - Record the active frontend technical stack (Next.js 14/15, Tailwind v3, Framer Motion, Zustand, next-themes).
   - Document the 3 candidate profiles (Alice Chen, Bob Martinez, Elena Rostova) as standard regression test benchmarks for the Employer Semantic Search Engine.
2. **Section 3: Monorepo Code Layout Specification**:
   - Update `src/` tree listing with newly established frontend subdirectories:
     - `src/types/` (`feynman.ts`, `employer.ts`, `living_graph.ts`, `chat_tree.ts`, `decay_quiz.ts`, `learner.ts`)
     - `src/store/` (`feynmanStore.ts`, `employerStore.ts`, `graphStore.ts`)
     - `src/components/feynman/` (`FeynmanCountdownTimer.tsx`, `FeynmanFeedbackCard.tsx`, `FeynmanTriggerButton.tsx`, `TimedFeynmanModal.tsx`, `index.ts`)
     - `src/components/employer/` (`EmployerSearchBar.tsx`, `CandidateCard.tsx`, `CandidateDossierModal.tsx`, `EvidenceGraphVisualizer.tsx`)
     - `src/mock/` (`candidates.ts`, `skill_graphs.ts`, `chat_trees.ts`, `decay_quizzes.ts`, `learners.ts`)

---

# 5. Verification & Implementation Roadmap

| Step | Action | Verifiable Success Criteria |
| :--- | :--- | :--- |
| **1. TypeScript Compilation** | Type check domain interfaces & mock datasets | `npx tsc --noEmit` exits with 0 errors across `src/types/` and `src/mock/`. |
| **2. Component Unit Testing** | Test `FeynmanFeedbackCard`, `EmployerSearchBar`, `CandidateCard` | React Testing Library passes 100% render, interaction, and accessibility tests. |
| **3. Offline Sync Validation** | Test IndexedDB caching under network throttle | Service Worker resolves queued actions within $\le 2.0\text{s}$ upon reconnect. |
| **4. Attestation Verification** | Validate mock STARK PCR0 signature formatting | Regex check matches valid ECDSA secp256k1 and SHA-256 PCR0 hex strings. |
| **5. Governance Document Sync** | Apply updates across all 6 workspace root governance docs | `verify_files_exist.py` and `verify_content_hashes.py` pass with 100% integrity. |

---
*End of Technical Blueprint — Explorer Frontend Employer & Governance Synchronization.*
