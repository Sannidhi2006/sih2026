# Handoff Report: Core Architecture & Pedagogical Audit
**Agent**: Explorer 1 (Architecture & Pedagogical Focus)  
**Target Milestone**: Milestone 1 (Discovery & Audit) $\to$ Milestone 2 (Core Architecture & System Specs Redesign)  
**Date**: 2026-08-16  
**Artifacts Generated**: `analysis.md`, `handoff.md`, `progress.md`, `BRIEFING.md`

---

## 1. Observation

A systematic audit across the 8 core architecture and pedagogical documents in the repository was conducted using `grep_search`, `find_by_name`, and `view_file`. Below are verbatim observations of legacy terms, state representations, and architectural patterns:

1. **`idea.md`**:
   - Line 5: `"It doesn't just 'teach'—it perfectly calibrates cognitive friction to guarantee deep mastery and demonstrated transfer... the platform acts as a **Permissioned Skill Vault**. It holds the cryptographically secure, un-gameable proof of their competence..."`
   - Line 11: `"The only data that leaves the enclave to enter the public Skill Vault is a mathematically verified ZKP that the user possesses the skill."`
   - Line 21-22: `"* **Atomic Micro-Proofs:** ... issues granular, atomic, verified micro-proofs. * **The Employer's Algorithm:** Employers query the Skill Vault and apply their own custom LLM logic to weight the micro-proofs based on their specific needs."`
   - Line 38: `"Credentials in the Skill Vault are not static degrees; they decay over time."`

2. **`PRD.md`**:
   - Line 12: `"**Cognitive Knowledge Tracing**: pyKT Framework (BKT / DKT / AKT) for Primary Mastery Tracking..."`
   - Line 22: `"...transforms human learning from static credentialing (degrees, static certificates, passive video courses) into a dynamic, mathematically verifiable protocol of active cognitive friction, continuous evaluation, and un-gameable mastery."`
   - Line 24: `"...issues cryptographically sealed **Atomic Micro-Proofs** generated inside GCP Confidential Space hardware TEE enclaves."`
   - Line 49: `"- **Goals**: Obtain un-gameable, cryptographically verifiable proofs of competence stored in a W3C VC compatible wallet; retain absolute privacy..."`
   - Line 55: `"- **Goals**: Query candidates' verified competence using Stripe-billed enterprise verification APIs or GraphQL queries; verify active un-decayed mastery; inspect mathematically sound STARK micro-proofs..."`
   - Line 80 (US-07): `"...As a learner, I want my mastery state tracked accurately using established knowledge tracing models."`
   - Line 116 (F1.2): `"...when a learner reaches a proof generation threshold (e.g. pyKT mastery >= 0.85 or Feynman protocol completion)..."`
   - Line 123 (F2.3): `"POMDP policy engine evaluating a 7-component state vector ($S_t = [\mathbf{v}_{\text{mastery}}, \mathbf{v}_{\text{misconception}}, ...]...)"`
   - Line 134 (F4.1): `"pyKT Mastery Engine (Primary Signal)..."`
   - Line 151 (F6.1): `"- **F6.1 Parametric Ebbinghaus Decay Function**: Verified skill mastery decays dynamically..."`
   - Line 168 (F9.1): `"- *Enterprise Talent Verification API ($499/mo base + per-verification usage)*: Programmatic GraphQL / REST API access for recruiters to query candidate skill profiles and verify STARK proofs."`
   - Line 296: `"local_mastery_state: Cached pyKT mastery vector \mathbf{v}_{\text{mastery}}."`

3. **`TRD.md`**:
   - Line 12: `"**Cognitive Knowledge Tracing**: pyKT Framework (BKT / DKT / AKT) for Primary Mastery Tracking..."`
   - Line 32: `"pyKT library running in Python/C++ microservice updating student mastery state \mathbf{v}_{\text{mastery}}."`
   - Line 153: `"BKT updates the probability P(L_t) that a learner has mastered skill node k at turn t:"`
   - Line 320-321: `"pykt_mastery_vector: Dict[str, float]"` in `SocraticDialogueState`.
   - Line 341: `"Tier 1: Unit & Component Tests: Test pyKT mastery updates..."`

4. **`architecture.md`**:
   - Line 374: `"...higher cumulative rewards (+0.098 to +0.310) and mastery gains (+0.183 to +0.264)..."`
   - Line 378 & 380: `"5.4 pyKT Knowledge Tracing Mastery Engine & Scoped NTKT Perplexity Engine... Cognitive state estimation and skill mastery tracking are anchored by pyKT... as the primary mastery signal:"`
   - Line 423: `"Mastered skills and completed curriculum DAG nodes are packaged into W3C Verifiable Credentials v2.0..."`
   - Line 506-509: `"#### A3.2 Cairo 1.0 Prover Interface (skill_mastery.cairo): pub trait IStwoM31SkillMasteryVerifier<TContractState>"`

5. **`docs/pedagogical_spec.md`**:
   - Line 21-22: `"1. **Knowledge Mastery Vector (\mathbf{M}_t \in [0, 1]^K)**: The probability p(L_k) that the student has mastered skill concept k in {1, ..., K}."`
   - Line 44: `"For each skill k, the probability of mastery p(L_t | obs_t) is updated upon observing response obs_t..."`
   - Line 60-63: `"p(L_0) = 0.20 (Prior mastery)... p(Guess) = 0.20 (Probability of guessing correctly without mastery)... p(Slip) = 0.10 (Probability of making a slip despite mastery)"`
   - Line 69-70: `"In our Socratic tutoring environment, the tutor cannot directly observe internal mental states (S_t)."`
   - Line 90 & 94: `"R(S_t, A_t, S_{t+1}) = w_m \cdot \Delta \text{Mastery} + ..."` and `"\Delta \text{Mastery} = \sum_{k=1}^K (p(L_{k, t+1}) - p(L_{k, t}))"`
   - Line 107-108: `"Over-weighting Engagement... if mastery delta \Delta Mastery <= 0... Over-weighting Mastery (w_m >> w_f)"`
   - Line 169: `"Plateauing... \Delta Mastery < 0.02 over 10 consecutive interactions."`

6. **`docs/efficacy_study_protocol.md`**:
   - Line 14: `"RQ2 (Learning Efficiency): How does time-on-task per mastered concept compare between treatment and control groups?"`
   - Line 65-66: `"...measuring baseline conceptual and procedural mastery... assessing immediate post-intervention mastery."`
   - Line 79: `"Learning Velocity (V_L) = (Concepts Mastered) / (Total Time on Task (Hours))"`

7. **`docs/consent_architecture.md`**:
   - Line 140: `"TELEMETRY_MASTERY_TRACKING"` in `granted_scopes`.
   - Line 198: `"Aggregated Mastery State"` in data lifecycle diagram.

8. **`docs/math_verification.md`**:
   - Lines 19, 33, 316, 337, 343, 355, 359: Use of "proof" refers strictly to mathematical theorem proving (SymPy / Lean 4 / Wolfram verification).

---

## 2. Logic Chain

1. **Premise 1 (Epistemic Impossibility)**: As recognized in `docs/pedagogical_spec.md` (Line 69) and `PROJECT.md`, internal mental states and "knowledge" cannot be directly read or observed from the human brain. Claiming to issue a "proof of knowledge" or "proof of competence" makes an epistemically invalid claim.
2. **Premise 2 (Behavioral Observation over 7 Vectors)**: What computational systems can record and verify is structured behavioral evidence under calibrated conditions across 7 distinct vectors:
   - Questioning ($v_1$), Application ($v_2$), Transfer ($v_3$), Explanation ($v_4$), Failure ($v_5$), Recovery ($v_6$), and Time ($v_7$).
3. **Premise 3 (Terminal State Re-grounding)**: Because "Mastery" implies a static, unobservable internal state, the terminal node state must be redefined to **`Demonstrated Competence`**, formally bounded as: *Evidence that the learner successfully demonstrated defined capabilities under the stated assessment conditions*.
4. **Premise 4 (Living Evidence Graph as Skill Vault)**: If human capability is dynamic, decaying over time ($v_7$), and multi-vectorial, the storage substrate (`Skill Vault`) is not a static certificate wallet; it is a **Living evidence graph of human capability**.
5. **Premise 5 (Employer Alignment)**: Recruiters do not need static certificate verification; they require an **Employer Semantic Capability Query API** to search across candidate evidence graph subgraphs for natural language capabilities, failure recovery, transfer depth, and longitudinal stability.
6. **Inference**: Therefore, all 8 documents require a coordinated rewrite that:
   - Replaces all legacy terms (`MASTERED`, `proof of competence`, `Certificate Wallet`, `mastery tracking`) with their evidence-graph equivalents.
   - Formalizes the 7 Evidence Vectors $(v_1, \dots, v_7)$ in state variables, reward functions, schemas, and Cairo interfaces.
   - Integrates the Employer Semantic Capability Query API.

---

## 3. Caveats

- **No Caveats on Target Document Scope**: All 8 assigned files (`architecture.md`, `TRD.md`, `PRD.md`, `idea.md`, `docs/pedagogical_spec.md`, `docs/efficacy_study_protocol.md`, `docs/consent_architecture.md`, `docs/math_verification.md`) were read in full and comprehensively audited.
- **Mathematical vs. Credential Proofs**: Occurrences of "proof" in `docs/math_verification.md` and related CAS contexts (e.g. Lean 4 formal logic proof, proof by contradiction) are mathematically valid and must be preserved as mathematical terminology, while being anchored as evidence for Vector $v_2$ (Application).
- **DigiLocker DPI Context**: DigiLocker is an external Indian national document repository referred to externally as a "digital wallet"; while internal terminology must use "Living Evidence Graph" and "Evidence-Backed Capability Profiles", external integration references to DigiLocker can acknowledge its role as a national credential transport repository.

---

## 4. Conclusion

1. The architectural and pedagogical documents require a complete, systematic terminology and conceptual alignment with the **Living Evidence Graph of Human Capability** and **Demonstrated Competence** model.
2. The concrete rewrite plan documented in `analysis.md` provides exact before/after snippets, section-by-section line references, and schema enhancements across all 8 documents.
3. The specification is fully actionable and ready for implementation by Implementer 1 in Milestone 2.

---

## 5. Verification Method

To independently verify this audit and prepare for Milestone 2:

1. **Grep Validation**:
   ```bash
   # Run grep for legacy terms across the 8 files to confirm exact line matching:
   rg -n -i "proof of competence|mastery|mastered|skill vault|certificate wallet" \
     PRD.md TRD.md architecture.md idea.md docs/
   ```
2. **Review Analysis Artifact**:
   - Inspect `.agents/teamwork_preview_explorer_arch_pedagogy/analysis.md` for exact before/after tables, mathematical formulations for the 7 Evidence Vectors, and data structure schemas.
3. **Invalidation Conditions**:
   - If any occurrence of `MASTERED` as a terminal node state is retained.
   - If `Skill Vault` is not explicitly defined as a "living evidence graph of human capability".
   - If the reward function in `docs/pedagogical_spec.md` fails to reflect the multi-vector evidence formulation.
