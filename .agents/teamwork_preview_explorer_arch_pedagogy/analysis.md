# Comprehensive Architectural & Pedagogical Document Audit
**Explorer 1: Architecture & Pedagogical Focus**  
**Working Directory**: `.agents/teamwork_preview_explorer_arch_pedagogy`  
**Date**: 2026-08-16  
**Scope**: `architecture.md`, `TRD.md`, `PRD.md`, `idea.md`, `docs/pedagogical_spec.md`, `docs/efficacy_study_protocol.md`, `docs/consent_architecture.md`, `docs/math_verification.md`

---

## Executive Summary

This audit establishes the blueprint for the **Smitrace Pivot**: transitioning from static credentialing, unobservable "proofs of knowledge", and certificate wallets to a **Living Evidence Graph of Human Capability** and **Capability Evidence Chains**.

### Core Findings:
1. **Epistemic Paradigm Shift**: Traditional systems claim to verify internal mental states ("knowledge" / "mastery"), which are fundamentally unobservable. The architecture must explicitly pivot to measuring, attesting, and composing verifiable behavioral observations across the **7 Evidence Vectors**:
   - $v_1$: Questioning (probing depth, query formation, curiosity vector)
   - $v_2$: Application (problem execution, task completion, computational accuracy)
   - $v_3$: Transfer (cross-domain synthesis, isomorphism mapping, novel contextualization)
   - $v_4$: Explanation (Feynman technique, teaching novice agent, causal breakdown)
   - $v_5$: Failure (productive struggle, error characterization, boundary exploration)
   - $v_6$: Recovery (self-correction without spoon-feeding, hint-assisted adaptation)
   - $v_7$: Time (temporal decay resistance, spaced retention, longitudinal stability)
2. **Terminal Node State Realignment**: The legacy terminal node status `MASTERED` / `mastery` must be universally replaced with **`Demonstrated Competence`**, formally defined as:
   > *Evidence that the learner successfully demonstrated defined capabilities under the stated assessment conditions.*
3. **Skill Vault Redefinition**: `Skill Vault` must be explicitly defined and architected as a **Living evidence graph of human capability**.
4. **Employer Product Pivot**: Enterprise recruiter workflows transition from static credential parsing to an **Employer Semantic Capability Query API** executing multi-vector semantic queries (natural language capability queries, longitudinal consistency, AI-assisted reasoning, transfer across domains) over the living evidence graph.
5. **Credentials Transformation**: Static certificates and certificate wallets transition to **Evidence-backed capability profiles** and verifiable capability graph subgraphs.

---

## 1. Comprehensive Legacy Terminology Audit

Below is the complete inventory of exact file paths, line numbers, verbatim text snippets, and classification for all legacy terms across the 8 audited documents.

### 1.1 `idea.md` (Total: 41 Lines)

| Line # | Legacy Term / Concept | Verbatim Text Snippet | Remediation Required |
| :--- | :--- | :--- | :--- |
| **5** | "mastery" | `...guarantee deep mastery and demonstrated transfer.` | Replace with `demonstrated competence across multidimensional capability vectors`. |
| **5** | "Skill Vault" / "proof of competence" | `...the platform acts as a **Permissioned Skill Vault**. It holds the cryptographically secure, un-gameable proof of their competence, packaging and routing these verifiable "Living Transcripts"...` | Explicitly define **Skill Vault** as a *Living evidence graph of human capability*. Replace "proof of their competence" with *verifiable capability evidence chains demonstrating competence under defined assessment conditions*. |
| **11** | "possesses the skill" / "Skill Vault" | `...The only data that leaves the enclave to enter the public Skill Vault is a mathematically verified ZKP that the user possesses the skill.` | Epistemic fix: We cannot prove a user "possesses" internal knowledge; reframe to: *attests that the learner successfully demonstrated defined capabilities under stated assessment conditions across the 7 evidence vectors*. |
| **21** | "Atomic Micro-Proofs" | `* **Atomic Micro-Proofs:** We do not issue a monolithic, subjective "Grade". The system issues granular, atomic, verified micro-proofs.` | Reframe to `Atomic Capability Evidence Records / Micro-Attestations of Demonstrated Competence`. |
| **22** | "Skill Vault" / "Employer's Algorithm" | `* **The Employer's Algorithm:** Employers query the Skill Vault and apply their own custom LLM logic to weight the micro-proofs based on their specific needs.` | Reframe to `Employer Semantic Capability Query API over the Living Evidence Graph`, allowing natural language queries for capability demonstrations, longitudinal consistency, and cross-domain transfer. |
| **31** | "micro-nodes" | `...calculates the geometric distance between the user's verified micro-nodes and the employer's desired node...` | Reframe to semantic distance over capability graph node subgraphs backed by $(v_1, \dots, v_7)$ evidence tuples. |
| **34** | "Proof of Teaching" | `To unlock "Proof of Teaching" for a skill node, the user must teach it.` | Explicitly anchor Feynman Protocol to Evidence Vectors $v_4$ (Explanation) and $v_3$ (Transfer). |
| **38** | "Credentials in the Skill Vault" | `Credentials in the Skill Vault are not static degrees; they decay over time.` | Explicitly anchor decay and spaced recall to Evidence Vector $v_7$ (Time). |

---

### 1.2 `PRD.md` (Total: 335 Lines)

| Line # | Legacy Term / Concept | Verbatim Text Snippet | Remediation Required |
| :--- | :--- | :--- | :--- |
| **8** | "Zero-Knowledge Proof Generation and Credential Signing" | `...Dedicated Hardware TEE ... for Zero-Knowledge Proof Generation and Credential Signing` | Reframe to `for Capability Evidence Attestation and Credential Signing`. |
| **12** | "Mastery Tracking" | `**Cognitive Knowledge Tracing**: pyKT Framework (BKT / DKT / AKT) for Primary Mastery Tracking...` | Replace with `Primary Competence & Evidence Tracking across 7 Evidence Vectors`. |
| **22** | "mastery" / "credentialing" | `...transforms human learning from static credentialing (degrees, static certificates, passive video courses) into a dynamic, mathematically verifiable protocol of active cognitive friction, continuous evaluation, and un-gameable mastery.` | Replace "un-gameable mastery" with `un-gameable demonstrated competence and living capability evidence graphs`. |
| **24** | "Atomic Micro-Proofs" | `...issues cryptographically sealed **Atomic Micro-Proofs** generated inside GCP Confidential Space hardware TEE enclaves.` | Reframe to `issues cryptographically sealed **Atomic Capability Evidence Records**`. |
| **26** | "Living Transcripts" / "W3C VC" | `These micro-proofs are packaged into **W3C Verifiable Credentials (VC) / Open Badges 3.0 (OB3.0)** JSON-LD envelopes... selectively unlocking verified "Living Transcripts"...` | Reframe to `Evidence-backed capability profiles` exporting subgraphs of the living evidence graph. |
| **32** | "pyKT Mastery Signal" | `4. **pyKT Mastery Signal & Narrowly Scoped NTKT**: Cognitive state estimation is anchored by pyKT ... as the primary mastery signal...` | Replace with `pyKT Capability Signal` tracking multi-vector evidence. |
| **47** | "seeking mastery" | `...seeking mastery in advanced distributed systems, quantum computing, and AI architecture.` | Replace with `seeking demonstrated competence and verifiable capability evidence`. |
| **49** | "proofs of competence" / "wallet" | `- **Goals**: Obtain un-gameable, cryptographically verifiable proofs of competence stored in a W3C VC compatible wallet; retain absolute privacy...` | Replace with `obtain un-gameable, cryptographically verifiable capability evidence chains exported as evidence-backed capability profiles;`. |
| **55** | "verified competence" / "un-decayed mastery" | `- **Goals**: Query candidates' verified competence using Stripe-billed enterprise verification APIs or GraphQL queries; verify active un-decayed mastery; inspect mathematically sound STARK micro-proofs...` | Replace with `execute semantic capability queries over candidate living evidence graphs; verify un-decayed demonstrated competence across the 7 evidence vectors;`. |
| **60** | "verified mastery" | `...no automated way to index new content or map verified mastery to national credit frameworks...` | Replace with `map verified demonstrated competence to national credit frameworks`. |
| **80** | "mastery state" | `| **US-07** | Alex (Learner) | As a learner, I want my mastery state tracked accurately... | pyKT engine computes BKT/DKT/AKT mastery probability distributions... |` | Update to `capability state / demonstrated competence tracking`. |
| **116** | "pyKT mastery >= 0.85" | `...invoked asynchronously *only* when a learner reaches a proof generation threshold (e.g. pyKT mastery >= 0.85 or Feynman protocol completion)...` | Replace with `reaches a Demonstrated Competence threshold ($p(L_k) \ge 0.85$ backed by multi-vector evidence)...`. |
| **123** | `v_mastery` | `...POMDP policy engine evaluating a 7-component state vector ($S_t = [\mathbf{v}_{\text{mastery}}, \mathbf{v}_{\text{misconception}}, ...]...$)` | Update state variable to $\mathbf{v}_{\text{competence}}$ parameterized across the 7 Evidence Vectors $(v_1, \dots, v_7)$. |
| **134** | "pyKT Mastery Engine" | `### Feature 4 (F4): pyKT Knowledge Tracing Signal... - **F4.1 pyKT Mastery Engine (Primary Signal)**...` | Rename to `pyKT Capability & Evidence Engine`. |
| **146-148**| "Proof of Teaching Insight (PoTI)" / "micro-proof" | `...Feynman PoT Stwo M31 STARK micro-proof is triggered inside the TEE enclave.` | Contextualize PoTI as scoring Vectors $v_4$ (Explanation) and $v_3$ (Transfer) generating an attested capability evidence record. |
| **151** | "Verified skill mastery decays" | `- **F6.1 Parametric Ebbinghaus Decay Function**: Verified skill mastery decays dynamically...` | Replace with `Demonstrated competence decays dynamically over elapsed time $\Delta t$ (Vector $v_7$: Time)`. |
| **158** | "prove conceptual mastery" | `- **F7.1 Asynchronous Reverse-Teaching**: Learners prove conceptual mastery by guiding the Lobotomized Turing Novice...` | Replace with `Learners demonstrate conceptual competence and cross-domain transfer...`. |
| **166** | "pyKT mastery tracking" | `- *Learner Free Tier*: Access to basic Socratic dialogue (50 turns/day), standard pyKT mastery tracking.` | Replace with `standard pyKT capability tracking`. |
| **168** | "Enterprise Talent Verification API" | `- *Enterprise Talent Verification API ($499/mo base + per-verification usage)*: Programmatic GraphQL / REST API access for recruiters to query candidate skill profiles and verify STARK proofs.` | Upgrade to `Employer Semantic Capability Query API` for natural language querying of living evidence graph subgraphs. |
| **172** | "DigiLocker wallets" | `- **F10.1 National DPI Integration**: Transmits W3C VC credentials directly to learner DigiLocker wallets...` | Clarify that external DigiLocker receives standard W3C VC credential packages representing capability profiles. |
| **296** | `local_mastery_state` / `v_mastery` | `local_mastery_state: Cached pyKT mastery vector \mathbf{v}_{\text{mastery}}` | Rename to `local_competence_state: Cached pyKT capability vector \mathbf{v}_{\text{competence}}`. |
| **317** | "proof completions" | `...on verified proof completions.` | Replace with `on verified capability demonstrations`. |
| **318** | "Employer Escrow Vaults" | `...upon cryptographic verification of required skill thresholds ($S(t) \ge \tau_{\text{required}}$).` | Clarify condition as verified capability evidence threshold over living evidence graph. |

---

### 1.3 `TRD.md` (Total: 405 Lines)

| Line # | Legacy Term / Concept | Verbatim Text Snippet | Remediation Required |
| :--- | :--- | :--- | :--- |
| **12** | "Mastery Tracking" | `**Cognitive Knowledge Tracing**: pyKT Framework (BKT / DKT / AKT) for Primary Mastery Tracking...` | Update to `Primary Competence & Evidence Tracking across 7 Evidence Vectors`. |
| **32** | "mastery state `v_mastery`" | `...updating student mastery state \mathbf{v}_{\text{mastery}}...` | Update to capability demonstration state $\mathbf{v}_{\text{competence}}$ parameterized across $(v_1, \dots, v_7)$. |
| **36** | "Web3 wallets" | `...and zero reliance on Web3 wallets in V1 core.` | Retain Web2 baseline note while framing credentials as evidence-backed capability profiles. |
| **153** | "mastered skill node" | `BKT updates the probability P(L_t) that a learner has mastered skill node k at turn t:` | Replace with `demonstrated competence on capability node k at turn t:`. |
| **280-302**| Rust Verifier SDK | `pub struct StwoM31ProofPackage { ... pub demonstrated_score: u32 ... }` | Retain `demonstrated_score`, add evidence vector tuple mask / metadata. |
| **320-321**| `pykt_mastery_vector` | `pykt_mastery_vector: Dict[str, float]` | Rename to `pykt_competence_vector: Dict[str, float]` and add `evidence_vector_scores: Dict[str, Dict[str, float]]`. |
| **341** | "pyKT mastery updates" | `Tier 1: Unit & Component Tests: Test pyKT mastery updates...` | Update to `Test pyKT capability updates...`. |
| **362** | `routeProofRoyalty` | `function routeProofRoyalty(address curator, uint256 proofId)...` | Appendix A: Rename/clarify as capability demonstration royalty. |
| **388** | `settleBounty` | `function settleBounty(bytes32 bountyId, address candidate, bytes calldata stwoProofPayload)...` | Appendix A: Relate payload to attested capability demonstration. |

---

### 1.4 `architecture.md` (Total: 558 Lines)

| Line # | Legacy Term / Concept | Verbatim Text Snippet | Remediation Required |
| :--- | :--- | :--- | :--- |
| **374** | "mastery gains" | `...demonstrated higher cumulative rewards (+0.098 to +0.310) and mastery gains (+0.183 to +0.264)...` | Replace with `competence gains`. |
| **378** | "Mastery Engine" | `### 5.4 pyKT Knowledge Tracing Mastery Engine & Scoped NTKT Perplexity Engine` | Rename to `5.4 pyKT Capability & Evidence Tracing Engine & Scoped NTKT Perplexity Engine`. |
| **380** | "skill mastery tracking" / "mastery signal" | `Cognitive state estimation and skill mastery tracking are anchored by pyKT... as the primary mastery signal:` | Replace with `Cognitive state estimation and capability demonstration tracking are anchored by pyKT... measuring evidence across the 7 Evidence Vectors:`. |
| **417** | "student wallets" | `...The platform issues standard W3C Verifiable Credentials directly to student wallets...` | Clarify as student credential repositories / DigiLocker packaging evidence-backed capability profiles. |
| **423** | "Mastered skills" | `Mastered skills and completed curriculum DAG nodes are packaged into W3C Verifiable Credentials v2.0 and Open Badges 3.0 (OB3.0) JSON-LD envelopes...` | Replace with `Nodes with Demonstrated Competence and their capability evidence chains are packaged into W3C Verifiable Credentials...`. |
| **506-519**| `skill_mastery.cairo` / `IStwoM31SkillMasteryVerifier` | `#### A3.2 Cairo 1.0 Prover Interface (skill_mastery.cairo): pub trait IStwoM31SkillMasteryVerifier...` | Rename to `demonstrated_competence.cairo` and `pub trait IStwoM31DemonstratedCompetenceVerifier`. |
| **530** | "credential proofs" | `...released upon verification of credential proofs.` | Replace with `released upon cryptographic verification of capability evidence chains.` |

---

### 1.5 `docs/pedagogical_spec.md` (Total: 323 Lines)

| Line # | Legacy Term / Concept | Verbatim Text Snippet | Remediation Required |
| :--- | :--- | :--- | :--- |
| **21-22** | "Knowledge Mastery Vector" / "mastered skill" | `1. **Knowledge Mastery Vector ($\mathbf{M}_t \in [0, 1]^K$)**: The probability $p(L_k)$ that the student has mastered skill concept $k \in \{1, \dots, K\}$.` | Replace with `1. **Demonstrated Competence Vector ($\mathbf{C}_t \in [0, 1]^K$)**: The probability $p(L_k)$ that the learner has demonstrated competence in capability node $k$, supported by evidence across the 7 Evidence Vectors.` |
| **44** | "probability of mastery" | `For each skill $k$, the probability of mastery $p(L_{t}\|obs_t)$ is updated...` | Replace with `probability of demonstrated competence $p(L_t \mid obs_t)$...`. |
| **60** | "Prior mastery" | `- $p(L_0) = 0.20$ (Prior mastery)` | Replace with `Prior competence probability`. |
| **62-63** | "without mastery" / "despite mastery" | `- $p(\text{Guess}) = 0.20$ (Probability of guessing correctly without mastery) - $p(\text{Slip}) = 0.10$ (Probability of making a slip despite mastery)` | Replace with `without demonstrated competence` / `despite competence`. |
| **69-70** | "cannot directly observe internal mental states" | `In our Socratic tutoring environment, the tutor cannot directly observe internal mental states ($S_t$).` | Expand into the foundational Core Philosophy: Internal knowledge is fundamentally unobservable; the system therefore builds and validates evidence across the 7 Evidence Vectors $(v_1, \dots, v_7)$. |
| **90-94** | `\Delta Mastery` | `R(S_t, A_t, S_{t+1}) = w_m \cdot \Delta \text{Mastery} + ...` where `\Delta \text{Mastery} = \sum (p(L_{k,t+1}) - p(L_{k,t}))` | Update formulation to $R(S_t, A_t, S_{t+1}) = w_c \cdot \Delta \text{Competence} + \dots$ where $\Delta \text{Competence}$ incorporates multi-vector evidence deltas. |
| **107-108**| `\Delta Mastery` / "Over-weighting Mastery" | `Cap engagement reward if mastery delta \Delta Mastery <= 0... | Over-weighting Mastery (w_m >> w_f)...` | Update to $\Delta \text{Competence}$ and `Over-weighting Immediate Competence`. |
| **169** | `\Delta Mastery < 0.02` | `Plateauing: \Delta Mastery < 0.02 over 10 consecutive interactions.` | Update to `\Delta \text{Competence} < 0.02`. |
| **195-216**| Timed Feynman Reflection | Section 5.2 | Explicitly map to Evidence Vectors $v_4$ (Explanation), $v_3$ (Transfer), and $v_7$ (Time). |
| **New** | 7 Evidence Vectors & Terminal State | (Missing formal multi-vector specification) | Add complete section detailing the 7 Evidence Vectors and the formal definition of Demonstrated Competence. |

---

### 1.6 `docs/efficacy_study_protocol.md` (Total: 169 Lines)

| Line # | Legacy Term / Concept | Verbatim Text Snippet | Remediation Required |
| :--- | :--- | :--- | :--- |
| **14** | "mastered concept" | `- **RQ2 (Learning Efficiency)**: How does time-on-task per mastered concept compare between treatment and control groups?` | Replace with `time-on-task per concept with Demonstrated Competence`. |
| **65** | "baseline ... mastery" | `...measuring baseline conceptual and procedural mastery...` | Replace with `measuring baseline conceptual and procedural competence`. |
| **66** | "post-intervention mastery" | `...assessing immediate post-intervention mastery.` | Replace with `assessing immediate post-intervention demonstrated competence`. |
| **79** | "Concepts Mastered" | `V_L = \frac{\text{Concepts Mastered}}{\text{Total Time on Task (Hours)}}` | Update formula to $V_L = \frac{\text{Capabilities with Demonstrated Competence}}{\text{Total Time on Task (Hours)}}$. |

---

### 1.7 `docs/consent_architecture.md` (Total: 265 Lines)

| Line # | Legacy Term / Concept | Verbatim Text Snippet | Remediation Required |
| :--- | :--- | :--- | :--- |
| **140** | `"TELEMETRY_MASTERY_TRACKING"` | `\"enum\": [ \"TELEMETRY_MASTERY_TRACKING\", ... ]` | Update enum scope to `\"TELEMETRY_COMPETENCE_EVIDENCE_TRACKING\"` (or support both with deprecation alias). |
| **198** | "Aggregated Mastery State" | `Session Telemetry | Aggregated Mastery State | Audit Consent Records` | Update diagram/header to `Aggregated Capability Evidence State`. |
| **216** | "digital document wallet" | `...India's DigiLocker platform (national digital document wallet)...` | Retain as description of external government service, while clarifying internal capability graph integration. |

---

### 1.8 `docs/math_verification.md` (Total: 361 Lines)

| Line # | Term Context | Assessment & Integration Required |
| :--- | :--- | :--- |
| **19, 33, 316, 337, 343, 355, 359** | "Formal Proof", "Logic Proofs", "proof by contradiction", "proof validation logs" | **Valid Mathematical Usage**: These occurrences refer to deterministic CAS theorem proving and algebraic derivation steps. **Required Pedagogical Alignment**: Formally document that CAS verification serves as the deterministic oracle for **Evidence Vector $v_2$ (Application)** and **Evidence Vectors $v_5 / v_6$ (Failure and Recovery)**, providing un-gameable step-level ground truth. |

---

## 2. Core Philosophy Shift: The 7 Evidence Vectors

### 2.1 The Epistemic Shift
Current EdTech and credentialing systems rely on an unprovable assumption: that an assessment or multiple-choice test verifies "knowledge" or "mastery" residing inside a human mind. 

**Our Epistemic Premise**:
1. Internal mental states are fundamentally unobservable and inaccessible to external computational systems.
2. What an AI or verification engine can observe is strictly behavioral evidence generated across diverse problem-solving conditions.
3. Therefore, the system abandons static claims of "knowledge possession" and instead builds, verifies, and maintains a **Living Evidence Graph of Human Capability** backed by **Capability Evidence Chains**.

### 2.2 Formal Mathematical Specification of the 7 Evidence Vectors

Every node $k$ in the Living Evidence Graph is associated with an Evidence Vector tuple:
$$\mathbf{E}_k(t) = \langle v_1(k, t), v_2(k, t), v_3(k, t), v_4(k, t), v_5(k, t), v_6(k, t), v_7(k, t) \rangle \in [0, 1]^7$$

```
                                  LIVING EVIDENCE GRAPH NODE (k)
                                               │
               ┌───────────────┬───────────────┼───────────────┬───────────────┐
               ▼               ▼               ▼               ▼               ▼
         v1: Questioning  v2: Application  v3: Transfer  v4: Explanation  v5: Failure
               │                                               │               │
               └───────────────────────┬───────────────────────┴───────────────┘
                                       ▼                               ▼
                                  v6: Recovery                     v7: Time
```

#### Vector Definitions & Metrics:
1. **$v_1$ — Questioning (Curiosity & Inquiry Vector)**:
   - *Definition*: Quality, depth, and structural insight of questions formulated by the learner during Socratic dialogue.
   - *Operational Metric*: Evaluates inquiry depth, conceptual framing, edge-case probing, and diagnostic inquiry level:
     $$v_1 = f_{\text{inquiry}}(\text{Depth}_{\text{query}}, \text{Relevance}_{\text{DAG}}, \text{Entropy}_{\text{prompt}})$$
2. **$v_2$ — Application (Problem Execution Vector)**:
   - *Definition*: Accuracy, computational correctness, and procedural execution on domain tasks.
   - *Operational Metric*: Deterministically verified by CAS Oracles (SymPy, Lean 4) for math/STEM or test suites for code:
     $$v_2 = \frac{N_{\text{correct\_steps}}}{N_{\text{total\_steps}}} \cdot (1 - \text{SlipPenalty})$$
3. **$v_3$ — Transfer (Cross-Domain Synthesis Vector)**:
   - *Definition*: Ability to apply principles to structurally isomorphic problems in foreign domains without prompting.
   - *Operational Metric*: Evaluated on unassisted transfer challenges:
     $$v_3 = \text{Score}_{\text{isomorphic\_target}} \cdot d_{\mathbb{B}}(\text{SourceDomain}, \text{TargetDomain})$$
4. **$v_4$ — Explanation (Causal Teaching Vector / Feynman Protocol)**:
   - *Definition*: Ability to explain causal mechanics to a novice persona (Lobotomized Turing Novice) using plain language and zero jargon.
   - *Operational Metric*: Proof of Teaching Insight ($\text{PoTI}$):
     $$v_4 = \text{PoTI} = 0.30 C_k + 0.35 R_k + 0.25 L_k - 0.40 S_k$$
5. **$v_5$ — Failure (Productive Struggle & Error Characterization)**:
   - *Definition*: Constructive engagement with difficulty, willingness to explore boundary conditions, and accurate misconception diagnosis.
   - *Operational Metric*: Persistence through high cognitive friction ($\phi \in [0.45, 0.65]$) without premature session abandonment:
     $$v_5 = \text{StruggleIndex} \cdot (1 - \text{BypassExploits})$$
6. **$v_6$ — Recovery (Self-Correction & Scaffolding Independence)**:
   - *Definition*: Ability to detect errors, reject incorrect hypotheses, and self-correct with minimal scaffolding.
   - *Operational Metric*: Trajectory gradient following failure:
     $$v_6 = \frac{\Delta \text{Accuracy}_{\text{post-hint}}}{\text{ScaffoldLevel}_{\text{provided}}}$$
7. **$v_7$ — Time (Longitudinal Stability & Retention Decay Resistance)**:
   - *Definition*: Retention of demonstrated competence across temporal delays $\Delta t$, measured via spaced micro-interventions and active recall.
   - *Operational Metric*: Parametric Ebbinghaus stability:
     $$v_7 = \exp\left(-\left(\frac{\Delta t}{S_k \cdot D_k \cdot R_k}\right)^\alpha\right)$$

---

## 3. Terminal State Shift: Demonstrated Competence

### 3.1 Formal Definition & Invalidation Conditions
In legacy documentation, the terminal state of a curriculum node was designated as `MASTERED`. This is permanently replaced by **`Demonstrated Competence`**.

> **Formal Definition of Demonstrated Competence**:
> *Evidence that the learner successfully demonstrated defined capabilities under the stated assessment conditions.*

### 3.2 Threshold Criteria for Transition to Demonstrated Competence
A curriculum node $k$ transitions to the state `Demonstrated Competence` if and only if:
1. **Knowledge Tracing Probability**: $P(L_k) \ge 0.85$ computed via pyKT (incorporating BKT/DKT/AKT).
2. **Multi-Vector Evidence Constraint**:
   $$\min(v_2, v_4, v_6) \ge 0.70 \quad \text{and} \quad v_7 \ge 0.50$$
3. **Assessment Conditions Attestation**: The interaction occurred under verified, non-sycophantic conditions attested by TEE hardware ($PCR_0$) and verified CAS Oracles.

### 3.3 State Transition Machine

```
┌─────────────────┐       Socratic Dialogue / Practice       ┌───────────────────────┐
│   UNEXPLORED    ├─────────────────────────────────────────►│     IN_PROGRESS       │
└─────────────────┘                                          │ (Accumulating v1..v6) │
                                                             └───────────┬───────────┘
                                                                         │
                            PoTI >= 0.85 & P(Lk) >= 0.85                 │
                            Multi-Vector Threshold Satisfied            │
                                                                         ▼
┌────────────────────────────────────────────────────────────────────────────────────┐
│                              DEMONSTRATED COMPETENCE                               │
│  "Evidence that the learner successfully demonstrated defined capabilities         │
│   under the stated assessment conditions"                                          │
└────────────────────────────────────────┬───────────────────────────────────────────┘
                                         │
                                         │ Temporal Decay (Delta t > tau_decay)
                                         ▼
┌────────────────────────────────────────────────────────────────────────────────────┐
│                    DEMONSTRATED COMPETENCE (DECAY_WARNING)                         │
│  (Trigger: Ambient Pop-Quiz or Explicit Timed-Feynman Reflection to refresh v7)    │
└────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 4. Employer Product Shift: Semantic Capability Query API

### 4.1 From Certificate Verification to Semantic Capability Graph Queries
Legacy systems allow employers to verify static certificate hashes or parse PDFs. In contrast, the Smitrace platform provides an **Employer Semantic Capability Query API** operating directly over the Living Evidence Graph.

### 4.2 Query Interface Capabilities:
1. **Natural Language Capability Queries**: Employers submit natural language queries describing required capabilities (e.g., *"Find candidates with demonstrated capability in distributed consensus failure recovery and cross-language AST parsing"*).
2. **Multi-Vector Evidence Filtering**: Employers filter candidates based on required evidence vector distributions:
   - High Transfer ($v_3 \ge 0.80$)
   - High Explanation / Teaching ($v_4 \ge 0.85$)
   - Rapid Error Recovery ($v_6 \ge 0.80$)
   - Longitudinal Consistency ($v_7 \ge 0.75$)
3. **Capability Evidence Chain Inspection**: Employers inspect attested interaction subgraphs showing exact problem contexts, Socratic friction, counter-arguments handled, and Feynman reverse-teaching explanations.
4. **Privacy-Preserving Attestation**: Candidates authorize selective subgraph disclosures via cryptographically signed W3C VC capability profiles without exposing raw personal chat logs.

---

## 5. Comprehensive File-by-File Rewrite Plan

Below is the concrete rewrite plan for all 8 audited documents, detailing exact sections, before/after replacements, and structural additions.

---

### 5.1 Plan for `idea.md`

| Section / Line | Target Content (Before) | Replacement & Enhancement (After) | Rationale |
| :--- | :--- | :--- | :--- |
| **Line 5** | `...guarantee deep mastery and demonstrated transfer. ...acts as a **Permissioned Skill Vault**. It holds the cryptographically secure, un-gameable proof of their competence, packaging and routing these verifiable "Living Transcripts"...` | `...guarantee demonstrated competence across multidimensional capability vectors. ...acts as a **Permissioned Skill Vault (Living Evidence Graph of Human Capability)**. It holds the cryptographically secure, un-gameable capability evidence chains demonstrating competence under defined assessment conditions, packaging and routing these verifiable "Evidence-Backed Capability Profiles"...` | Explicit definition of Skill Vault; removes "proof of competence" and "mastery". |
| **Line 11** | `...The only data that leaves the enclave to enter the public Skill Vault is a mathematically verified ZKP that the user possesses the skill.` | `...The only data that leaves the enclave to enter the public Skill Vault is a cryptographically attested capability evidence package confirming that the learner successfully demonstrated defined capabilities under the stated assessment conditions across the 7 Evidence Vectors.` | Epistemic correction: we cannot prove internal possession of skill, only attested demonstration. |
| **Line 21-22** | `* **Atomic Micro-Proofs:** ...issues granular, atomic, verified micro-proofs. * **The Employer's Algorithm:** Employers query the Skill Vault and apply their own custom LLM logic...` | `* **Atomic Capability Evidence Records:** ...issues granular, atomic, verified capability evidence records across the 7 Evidence Vectors. * **Employer Semantic Capability Query API:** Employers execute natural language queries over the living evidence graph, evaluating candidates on capability demonstrations, longitudinal consistency, failure recovery, and cross-domain transfer.` | Realignment of employer product from certificate parsing to graph querying. |
| **Line 31** | `...calculates the geometric distance between the user's verified micro-nodes and the employer's desired node...` | `...computes geometric and topological distance across candidate capability evidence graph subgraphs against the employer's target capability specification...` | Multidimensional evidence graph query formulation. |
| **Line 33-36** | Section 5 (Feynman Protocol) | Add explicit mapping of Feynman reverse-teaching to **Evidence Vector $v_4$ (Explanation)** and **Evidence Vector $v_3$ (Transfer)**. | Integrates 7 Evidence Vectors. |
| **Line 37-41** | Section 6 (Decay) | Add explicit mapping of parametric decay and spaced micro-friction to **Evidence Vector $v_7$ (Time)**. | Integrates 7 Evidence Vectors. |

---

### 5.2 Plan for `PRD.md`

| Section / Line | Target Content (Before) | Replacement & Enhancement (After) | Rationale |
| :--- | :--- | :--- | :--- |
| **Section 1.1 (Lines 22-26)** | "...un-gameable mastery", "Atomic Micro-Proofs", "Living Transcripts" | Replace with "...un-gameable demonstrated competence across the 7 Evidence Vectors", "**Atomic Capability Evidence Records**", and "**Evidence-Backed Capability Profiles** representing living evidence graph subgraphs". | Universal paradigm shift. |
| **Section 1.2 (Line 32)** | `4. **pyKT Mastery Signal & Narrowly Scoped NTKT**... as the primary mastery signal...` | `4. **pyKT Competence Signal & Multi-Vector Evidence Tracking**... tracking demonstrated competence across the 7 Evidence Vectors...` | Reframe knowledge tracing from mastery to multi-vector evidence. |
| **Section 1.2 (Line 34)** | `6. **Demonstrated Transfer via Feynman Protocol**... issuing credentials when normalized Proof of Teaching Insight (PoTI) >= 0.85...` | Explicitly state: Feynman Protocol generates evidence for Vector $v_4$ (Explanation) and Vector $v_3$ (Transfer), gating the node transition to Demonstrated Competence. | Vector integration. |
| **Section 2.1-2.2 (Lines 47-55)** | Persona 1 & 2 goals: "proofs of competence stored in a W3C VC compatible wallet", "verify active un-decayed mastery" | Persona 1: "Obtain un-gameable, cryptographically verifiable capability evidence chains exported as evidence-backed capability profiles". Persona 2: "Execute semantic capability queries over candidate living evidence graphs; verify active un-decayed demonstrated competence across the 7 evidence vectors". | Persona realignment. |
| **Section 4 / F4 (Lines 133-142)**| `F4.1 pyKT Mastery Engine (Primary Signal)` | Rename to `F4.1 pyKT Capability & Evidence Engine`. Specify that $P(L_k)$ estimates the probability of Demonstrated Competence. | Terminology update. |
| **Section 4 / F6 (Lines 150-156)**| `F6.1 Parametric Ebbinghaus Decay Function`: "Verified skill mastery decays..." | "Demonstrated competence decays dynamically over elapsed time $\Delta t$ according to Evidence Vector $v_7$ (Time)..." | Vector $v_7$ anchoring. |
| **Section 4 / F8 (Lines 161-163)**| `F8.1 Standardized Payload Wrapping` | Update payload schema to package the 7 Evidence Vector scores $(v_1, \dots, v_7)$, assessment conditions, and TEE attestation into the W3C VC JSON-LD credential envelope. | Evidence payload definition. |
| **Section 4 / F9 (Line 168)** | `Enterprise Talent Verification API` | Re-specify as `Employer Semantic Capability Query API`, detailing natural language semantic queries, vector filtering $(v_1..v_7)$, and capability subgraph inspection. | Employer product shift. |
| **Section 6 / Line 296** | `local_mastery_state: Cached pyKT mastery vector v_mastery` | `local_competence_state: Cached pyKT capability vector \mathbf{v}_{\text{competence}}` | Schema cleanliness. |

---

### 5.3 Plan for `TRD.md`

| Section / Line | Target Content (Before) | Replacement & Enhancement (After) | Rationale |
| :--- | :--- | :--- | :--- |
| **Section 1.1 (Lines 31-36)** | Table entries referring to "mastery state `v_mastery`", "credential proofs" | Update entries to reference `competence state v_competence`, `7 Evidence Vectors`, and `evidence-backed capability profiles`. | Alignment with TRD stack. |
| **Section 2.4 (Lines 150-179)**| `BKT updates the probability P(L_t) that a learner has mastered skill node k...` | `BKT updates the probability P(L_t) that a learner demonstrates competence on capability node k...` Add formula mapping multi-vector observation weights into BKT/AKT updates. | Algorithmic precision. |
| **Section 3.1 (Lines 280-302)**| Rust Host Verifier SDK `StwoM31ProofPackage` | Augment `StwoM31ProofPackage` with field `pub evidence_vector_mask: u32` and `pub assessment_condition_hash: [u8; 32]`. | Data structure update for evidence vectors. |
| **Section 3.2 (Lines 308-334)**| `SocraticDialogueState` (Python) | Replace `pykt_mastery_vector: Dict[str, float]` with `pykt_competence_vector: Dict[str, float]` and add `evidence_vector_state: Dict[str, Dict[str, float]]` storing $(v_1, \dots, v_7)$. | LangGraph state schema alignment. |
| **Section 4.1 (Lines 340-346)**| 5-Tier Testing Matrix | Update Tier 1 & Tier 2 test descriptions to test multi-vector evidence accumulation and Demonstrated Competence threshold gates. | QA alignment. |

---

### 5.4 Plan for `architecture.md`

| Section / Line | Target Content (Before) | Replacement & Enhancement (After) | Rationale |
| :--- | :--- | :--- | :--- |
| **Section 5.1 (Lines 333-343)**| Tri-Agent Architecture | Add explicit description of how System 1, System 2, and Red Team record observations across the 7 Evidence Vectors $(v_1, \dots, v_7)$. | Core architecture integration. |
| **Section 5.4 (Lines 378-390)**| `5.4 pyKT Knowledge Tracing Mastery Engine` | Rename to `5.4 pyKT Capability & Evidence Tracing Engine`. Define the state update across all 7 Evidence Vectors. Document Demonstrated Competence as the terminal state. | Architecture specification. |
| **Section 6.3 (Lines 421-425)**| `6.3 Standardized W3C Verifiable Credentials & OB3.0 Envelopes`: "Mastered skills..." | "Nodes with Demonstrated Competence and their capability evidence chains are packaged into W3C Verifiable Credentials v2.0..." | VC payload structure. |
| **Section 6.5 (NEW SECTION)** | (Missing section on Employer Semantic Capability Query API) | Add **Section 6.5: Employer Semantic Capability Query API Engine**, specifying natural language query parsing, vector cosine & hyperbolic distance filtering over candidate evidence graphs, and capability chain attestation. | Missing core product architecture. |
| **Appendix A3 (Lines 506-519)**| `IStwoM31SkillMasteryVerifier` in `skill_mastery.cairo` | Rename interface to `IStwoM31DemonstratedCompetenceVerifier` in `demonstrated_competence.cairo`. | Contract interface update. |

---

### 5.5 Plan for `docs/pedagogical_spec.md`

| Section / Line | Target Content (Before) | Replacement & Enhancement (After) | Rationale |
| :--- | :--- | :--- | :--- |
| **Section 1.1 (Lines 21-22)** | `1. Knowledge Mastery Vector (\mathbf{M}_t \in [0, 1]^K): The probability p(L_k) that the student has mastered skill concept k...` | `1. Demonstrated Competence Vector (\mathbf{C}_t \in [0, 1]^K): The probability p(L_k) that the learner demonstrates competence in capability node k, backed by observations across the 7 Evidence Vectors (v_1..v_7).` | Core state variable update. |
| **Section 1.3 (Lines 67-80)** | `Connection to POMDP State Vector`: "cannot directly observe internal mental states..." | Expand into **Foundational Epistemic Philosophy**: Internal knowledge is fundamentally unobservable; the POMDP belief state $b(S_t)$ tracks evidence across the **7 Evidence Vectors**. | Epistemic foundation. |
| **Section 1.4 (NEW SECTION)** | (Missing detailed 7 Evidence Vectors spec) | Add **Section 1.4: Multi-Dimensional Capability Evidence Vectors**, providing full mathematical formulas, telemetry inputs, and normalization bounds for $v_1$ through $v_7$. | Complete pedagogical specification. |
| **Section 2.1 (Lines 87-99)** | Reward Function: $R(S_t, A_t, S_{t+1}) = w_m \cdot \Delta \text{Mastery} + \dots$ | Update reward formula to $R(S_t, A_t, S_{t+1}) = w_c \cdot \Delta \text{Competence} + w_e \cdot \Delta \text{Engagement} - w_t \cdot \text{Cost}_{\text{time}} - w_f \cdot \text{FrustrationPenalty}$, where $\Delta \text{Competence}$ is the multi-vector weighted evidence delta $\sum_{j=1}^7 \omega_j \Delta v_j$. | RL policy formulation. |
| **Section 3 & 4 (Lines 107-174)**| References to `\Delta Mastery` in tables and ZPD operationalization | Replace all instances with $\Delta \text{Competence}$ and link ZPD selection to evidence vector gaps. | Consistency. |
| **Section 5.2 (Lines 195-216)**| Timed Feynman Reflection Protocol | Explicitly document PoTI as the quantitative scorer for $v_4$ (Explanation) and $v_3$ (Transfer), and stability boost as $v_7$ (Time). | Vector alignment. |
| **Section 7 (NEW SECTION)** | (Missing Terminal State Specification) | Add **Section 7: Terminal State Specification — Demonstrated Competence**, defining exact criteria, threshold gates ($P(L_k) \ge 0.85$, $\min(v_2, v_4, v_6) \ge 0.70$, $v_7 \ge 0.50$), and attestation requirements. | Formal specification of terminal state. |

---

### 5.6 Plan for `docs/efficacy_study_protocol.md`

| Section / Line | Target Content (Before) | Replacement & Enhancement (After) | Rationale |
| :--- | :--- | :--- | :--- |
| **Section 1.1 (Line 14)** | `RQ2 (Learning Efficiency): How does time-on-task per mastered concept compare...` | `RQ2 (Learning Efficiency): How does time-on-task per concept with Demonstrated Competence compare...` | Research question realignment. |
| **Section 3.2 (Lines 64-67)**| Pre/Post Assessment measuring "baseline ... mastery" and "post-intervention mastery" | Pre/Post Assessment measuring "baseline conceptual/procedural competence" and "post-intervention demonstrated competence across application ($v_2$), transfer ($v_3$), and explanation ($v_4$) vectors". | Assessment instrumentation alignment. |
| **Section 4 (Line 79)** | Learning Velocity: $V_L = \frac{\text{Concepts Mastered}}{\text{Total Time on Task (Hours)}}$ | $V_L = \frac{\text{Capabilities with Demonstrated Competence}}{\text{Total Time on Task (Hours)}}$ | Primary outcome metric formula update. |
| **Section 4.1 (NEW)** | (Missing multi-vector study metric) | Add metric **Multi-Vector Evidence Growth Index ($\text{EGI}$)** evaluating pre/post growth across $v_1$ through $v_7$. | Efficacy study enhancement. |

---

### 5.7 Plan for `docs/consent_architecture.md`

| Section / Line | Target Content (Before) | Replacement & Enhancement (After) | Rationale |
| :--- | :--- | :--- | :--- |
| **Section 3.3 (Line 140)** | `\"TELEMETRY_MASTERY_TRACKING\"` in `granted_scopes` | Add `\"TELEMETRY_COMPETENCE_EVIDENCE_TRACKING\"` to enum (retaining alias for backward compatibility). | Consent schema alignment. |
| **Section 4.2 (Line 198)** | Diagram header: `Aggregated Mastery State` | Update diagram header to `Aggregated Capability Evidence State`. | Diagram consistency. |
| **Section 5.1 (Line 216)** | `DigiLocker platform (national digital document wallet)` | Retain DigiLocker description while adding clarifying note on how capability profiles and W3C VC evidence envelopes are routed to national DPI. | Conceptual clarity. |

---

### 5.8 Plan for `docs/math_verification.md`

| Section / Line | Target Content (Before) | Replacement & Enhancement (After) | Rationale |
| :--- | :--- | :--- | :--- |
| **Section 1 (Lines 1-24)** | Architectural Overview & Design Philosophy | Add explicit statement anchoring CAS verification as the deterministic ground truth oracle for **Evidence Vector $v_2$ (Application)** and **Evidence Vectors $v_5 / v_6$ (Failure & Recovery)**. | Connects math engine to 7 Evidence Vectors. |
| **Section 6 (Lines 335-361)**| Socratic Evaluation Flow & Student Visibility Control | Document how intermediate step verification events (`math_verification_event_v2.json`) directly update the learner's capability evidence chain without exposing solutions. | Capability evidence chain mechanics. |

---

## 6. Synthesis & Execution Summary for Milestone 2

| Target Document | Primary Pivot Actions | Complexity / Risk | Implementer Target |
| :--- | :--- | :--- | :--- |
| **`idea.md`** | Redefine Skill Vault as Living Evidence Graph; replace mastery with demonstrated competence; pivot employer algorithm to Semantic Capability Query API. | Low | Implementer 1 |
| **`PRD.md`** | Full terminology scrub (mastery -> demonstrated competence); integrate 7 Evidence Vectors into F4, F6, F8; specify Employer Semantic Capability Query API in F9/F8. | Medium | Implementer 1 |
| **`TRD.md`** | Update LangGraph `SocraticDialogueState` & Rust SDK with evidence vector state; update BKT equations and test matrix. | Medium | Implementer 1 |
| **`architecture.md`** | Update Section 5 & 6; add Section 6.5 (Employer Semantic Capability Query API); rename Cairo verifier trait to `IStwoM31DemonstratedCompetenceVerifier`. | Medium | Implementer 1 |
| **`docs/pedagogical_spec.md`** | Add Section 1.4 (7 Evidence Vectors) & Section 7 (Demonstrated Competence Terminal State); update POMDP reward function and state vector. | High | Implementer 1 |
| **`docs/efficacy_study_protocol.md`** | Update RQ2, outcome measures ($V_L$), and instrumentation to evaluate multi-vector demonstrated competence. | Low | Implementer 1 |
| **`docs/consent_architecture.md`** | Update scope enum (`TELEMETRY_COMPETENCE_EVIDENCE_TRACKING`) and telemetry lifecycle headers. | Low | Implementer 1 |
| **`docs/math_verification.md`** | Anchor CAS verification to Evidence Vectors $v_2, v_5, v_6$ and step-level capability evidence chains. | Low | Implementer 1 |

All findings and rewrite plans are fully formulated and ready for immediate, deterministic execution by Implementers in Milestone 2.
