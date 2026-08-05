# Handoff Report — Explorer 1 (Milestone 1: Enclaves, ZKP Protocols & Temporal Decay)

**Agent ID**: Explorer 1 (`teamwork_preview_explorer_m1_1`)  
**Target Recipient**: Main Agent (`0acdc365-5611-42c2-a2bf-68c23bbe8d56`) / Implementer Agent  
**Handoff Type**: Soft Handoff  
**Date**: 2026-08-05  

---

## 1. Observations

1. **System Vision & Core Requirements (`idea.md`)**:
   - Lines 10-11: *"To balance massive LLM compute requirements with absolute self-sovereign privacy, the intelligence layer runs in cryptographically sealed cloud environments (e.g., AWS Nitro, GCP Confidential Space). Raw cognitive telemetry ... is processed inside the enclave. The only data that leaves the enclave to enter the public Skill Vault is a mathematically verified ZKP..."*
   - Lines 37-41: *"Credentials in the Skill Vault are not static degrees; they decay over time... Push Notification Pop-Quizzes... Pre-Requisite Gates..."*

2. **Secure Cloud Enclave Capabilities**:
   - AWS Nitro Enclaves provide hardware-isolated EC2 execution boundaries without host SSH/root/console access, using `/dev/nsm` to issue PCR-bound attestation documents (`PCR0` image hash, `PCR3` IAM role). KMS key policies (`kms:RecipientProperties:PCR0`) ensure decryption keys are released strictly to authorized enclave binaries. Latency overhead is $<2\%$.
   - GCP Confidential Space provides containerized confidential VMs (AMD SEV-SNP/Intel TDX) with TPM 2.0 quotes converted to OIDC tokens via GCP Workload Identity Federation & GCP KMS.
   - Azure Confidential Computing offers AMD SEV-SNP VMs and Intel SGX enclaves integrated with Microsoft Azure Attestation (MAA) and Azure Key Vault / Managed HSM.

3. **ZKP Protocols & Circuit Frameworks**:
   - **Groth16**: Constant 128-byte proof size, $<2\text{ ms}$ verification time, but requires per-circuit trusted setup ceremonies. Best suited for on-chain settlement contracts with strict gas limits.
   - **PLONK / Honk (Barretenberg)**: Universal setup (Powers of Tau), customizable gates, lookup tables (Plookup), ~500B proof size, ~5ms verification. Ideal for domain-specific skill micro-proof circuits.
   - **Noir DSL**: Rust-inspired DSL compiling to ACIR, allowing circuit logic (scoring, friction checks, threshold checks) to run on Barretenberg/PLONK backends without manual R1CS constraint plumbing.
   - **SP1 zkVM**: Executes arbitrary Rust RISC-V binaries, allowing complex scoring engines and LLM cognitive telemetry routines to emit succinct proofs.

4. **Cryptographic Half-Life & Temporal Decay Model**:
   - Modified Ebbinghaus Forgetting Curve formula:
     $$M(t) = M_0 \cdot \exp\left( -\left( \frac{\Delta t}{S \cdot D \cdot R} \right)^\alpha \right)$$
   - Half-life formula:
     $$T_{1/2} = S \cdot D \cdot R \cdot (\ln 2)^{1/\alpha}$$
   - Trigger mechanics: Warning threshold ($0.70 \cdot M_0$), Critical threshold ($0.50 \cdot M_0$, triggering 3-minute pop-quiz), Expiration threshold ($0.30 \cdot M_0$).
   - Prerequisite gating: Access to advanced node requires $M_{\text{prereq}}(t) \ge 0.75$; otherwise locks node and prepends a 5-minute Socratic refresher.
   - Recursive proof update: Uses folding schemes (Nova / Supernova) to update credential state commitments $C_k = \text{PoseidonHash}(\text{SkillID}, \text{LearnerPubkey}, M_k, t_k)$ in $O(1)$ verification time.

---

## 2. Logic Chain

1. **Premise**: Self-sovereign learner privacy requires raw telemetry (keystrokes, biometric response rates, Socratic interaction logs) to never exist in plain text outside encrypted RAM boundaries owned by the learner.
2. **Step 1 (Hardware Boundary)**: Deploying the Socratic evaluation engine inside an **AWS Nitro Enclave** guarantees that cloud operators, host hypervisors, and external attackers cannot dump enclave RAM or eavesdrop on client TLS sessions. Attestation bound via NSM (`PCR0`) ensures only unmodified code can decrypt telemetry encryption keys stored in AWS KMS.
3. **Step 2 (Zero-Knowledge Transmutation)**: To convert enclave-side evaluations into public credentials without leaking telemetry, the enclave runs a **Noir / Barretenberg ZKP Prover**. The prover takes private witness $w = \{\text{raw\_telemetry}, \text{secret\_key}\}$ and generates proof $\pi$ certifying public statement $x = \{\text{skill\_node\_id}, M_0, \text{pub\_key}, \text{timestamp}\}$.
4. **Step 3 (Continuous Credential Validity)**: Because skills naturally atrophy without practice, dynamic masteries $M(t)$ decay continuously according to the parameterized Ebbinghaus curve. When $M(t)$ crosses critical thresholds, automated pop-quizzes or prerequisite gates force re-verification.
5. **Step 4 (Recursive State Chaining)**: Using Nova/Supernova recursive proof folding, updated ZKP credentials overwrite previous state commitments in $O(1)$ space and verification time, preventing blockchain storage explosion.

---

## 3. Caveats

- **Hardware Dependency**: Full Nitro attestation testing requires active AWS EC2 Nitro instance privileges with `/dev/nsm` driver access; local development must rely on mock enclave hypervisors or Nitro Enclaves CLI in sandbox mode.
- **Prover Resource Consumption**: Compiling large Noir/SP1 circuits with complex embedding calculations requires significant RAM (>16GB) inside the enclave; offloading or chunking circuits into micro-proofs is recommended.
- **Parametric Calibration**: Mathematical decay parameters ($\gamma \approx 0.45$, $\alpha \approx 0.65$, base difficulty $D$) require empirical calibration against real learner retention datasets during beta trials.

---

## 4. Conclusion & Recommended Tech Stack

- **Secure Cloud Enclave**: AWS Nitro Enclaves (Primary for low-latency scoring & NSM KMS integration) + GCP Confidential Space (Secondary for containerized batch proving).
- **ZKP Toolkit**: **Noir DSL** compiled to **Barretenberg (Honk/PLONK)** for atomic micro-proofs; **SP1 zkVM** for high-dimensional telemetry scoring logic.
- **Credential Storage**: On-chain EVM L2 / Decentralized verifier contract maintaining Poseidon state commitments.
- **Decay Engine**: Automated background scheduler evaluating the modified Ebbinghaus retention curve $M(t)$ and triggering pop-quiz push notifications or prerequisite gates.

---

## 5. Verification Method

To independently verify the research deliverables:
1. **Inspect Research Artifacts**:
   - `c:\Users\Vinyas G M\OneDrive\Desktop\SIH\.agents\teamwork_preview_explorer_m1_1\research_enclaves_zkp.md`
2. **Math Model Verification**:
   - Evaluate formula $M(t) = M_0 \cdot \exp\left(-\left(\frac{\Delta t}{S \cdot D \cdot R}\right)^\alpha\right)$ at $\Delta t = T_{1/2}$. Verify that $M(T_{1/2}) = 0.50 \cdot M_0$.
3. **Noir Circuit Compilation Check**:
   - Verify sample Noir circuit structure (`main.nr`) in Section 2.2 of `research_enclaves_zkp.md` conforms to Aztec Noir v0.30+ specification.

---

## 6. Remaining Work (Soft Handoff Next Steps)

1. **Implementer Milestone**: Translate Noir circuit specifications in `research_enclaves_zkp.md` into executable Noir circuit files (`.nr`) and Barretenberg verifier smart contracts.
2. **Enclave Containerization**: Package the System 2 Director RL Agent and scoring engine into an AWS Nitro `.eif` container image with NSM client bindings.
3. **Decay Engine Integration**: Code the TypeScript / Python decay evaluation module implementing the Ebbinghaus math functions for the orchestration backend.
