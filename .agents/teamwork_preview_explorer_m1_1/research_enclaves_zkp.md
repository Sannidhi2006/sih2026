# Technical Deep Dive: Secure Cloud Enclaves, Zero-Knowledge Proofs, and Cryptographic Temporal Decay

**Author**: Explorer 1 (teamwork_preview_explorer)  
**Target Module**: Section 1 (Secure Cloud Enclaves & Zero-Knowledge Proofs) & Section 6 (Cryptographic Half-Life & Temporal Decay)  
**Status**: Completed Research & Architecture Specification  
**Date**: 2026-08-05  

---

## Executive Summary

To achieve self-sovereign privacy while leveraging high-performance large language model (LLM) compute, the platform decouples **private cognitive evaluation** from **public credential verification**. 

1. **Secure Cloud Enclaves (SCEs)** form an un-hackable, hardware-isolated execution sandbox where raw learner interaction logs, biometric response rates, keystroke dynamics, and Socratic dialogues are processed.
2. **Zero-Knowledge Proofs (ZKPs)** translate high-dimensional telemetry scoring inside the enclave into succinct, mathematically un-forgeable atomic micro-proofs published to the public **Skill Vault**.
3. **Cryptographic Half-Life & Temporal Decay** models human memory retention (Ebbinghaus forgetting curve modified by cognitive friction and recency) directly within the credential verification protocol, enforcing continuous mastery maintenance via micro-friction push notifications and dynamic prerequisite gating.

---

## Section 1: Secure Cloud Enclaves (SCE) Benchmark & Architecture

### 1.1 Comparative Analysis: AWS Nitro Enclaves vs. GCP Confidential Space vs. Azure Confidential Computing

| Dimension | AWS Nitro Enclaves | GCP Confidential Space | Azure Confidential Computing |
| :--- | :--- | :--- | :--- |
| **Underlying Hardware TEE** | AWS Nitro System (Custom ASIC/Hypervisor Isolation) | AMD SEV-SNP / Intel TDX | AMD SEV-SNP / Intel SGX / Intel TDX |
| **Isolation Boundary** | Virtual machine partition with **no persistent storage**, no interactive access (no SSH, no root, no console), no external network interface except `virtio-vsock` to host. | Confidential VM running hardened minimal Container OS (COS) with encrypted memory (`SEV-SNP`). | Confidential VM (AMD SEV-SNP) or Enclave Application (Intel SGX enclaves with enclave memory encryption). |
| **Attestation Engine** | **Nitro Security Module (NSM)** driver producing signed attestation documents with Platform Configuration Registers (**PCR0 - PCR4**). | **TPM 2.0 Quote** + AMD SEV-SNP Hardware Report routed through GCP Attestation Service to yield **OIDC Tokens**. | **Microsoft Azure Attestation (MAA)** issuing JWTs bound to SGX Quotes or AMD SEV-SNP measurements. |
| **KMS Key Release Integration** | **AWS KMS Key Policies**: `kms:RecipientProperties` matching PCR values (PCR0 enclave image hash, PCR8 IAM role, etc.). | **GCP Workload Identity Federation & GCP KMS**: OIDC token presented to WIF releases decryption key to container. | **Azure Key Vault / Managed HSM**: MAA token validation releases keys directly to AMD SEV-SNP guest memory. |
| **Memory Encryption & Protection** | Memory allocated to enclave is completely carved out from host OS/hypervisor; host cannot read memory. | Full memory encryption via AMD SEV-SNP (AES-128/256 keys generated per VM launch inside AMD Secure Processor). | Memory encrypted via AES-128/256 memory controller (AMD SEV-SNP or Intel SGX PRM - Processor Reserved Memory). |
| **Network & I/O Channel** | Strictly `virtio-vsock` socket communication between host EC2 parent and enclave. No public IP or NIC. | Standard virtual NIC protected by TLS/mTLS termination inside confidential container OS. | Standard vNIC protected by TLS inside guest VM or SGX enclave boundary. |
| **Cold Start Latency** | **1.2s - 3.5s** (EC2 Nitro enclave spawn time from pre-warmed host image). | **15s - 45s** (Confidential VM boot + COS boot + container image pull). | **10s - 30s** (Confidential VM launch) or **<500ms** (Intel SGX process execution). |
| **Compute / Memory Overhead** | Overhead: **< 2%** CPU/RAM penalty. Memory must be statically dedicated from parent EC2 instance. | Overhead: **3% - 7%** CPU/Memory latency penalty due to memory encryption & SEV-SNP memory paging. | Overhead: **2% - 5%** (SEV-SNP VM) / up to **15-20%** for Intel SGX EPC page swapping. |
| **Ideal Architectural Role** | **Core Scoring Engine & ZKP Prover**: Fast, minimal overhead, hardware-isolated micro-services consuming raw telemetry over vsock. | **Stateless Batch Prover & Model Fine-Tuning**: Secure containerized execution of large scoring jobs or offline model runs. | **Multi-Party Data Aggregation & SGX Enclave Tasks**: High-security isolated micro-services with direct MAA JWT token validation. |

---

### 1.2 Hardware Root of Trust & Attestation Mechanics

```
 [ Hardware Root of Trust: AMD SEV-SNP / AWS NSM ]
                         │
                         ▼
┌──────────────────────────────────────────────────────────┐
│                   Secure Cloud Enclave                   │
│                                                          │
│  1. Compute Image Hash ──► PCR0 / TPM Measurement         │
│  2. App Binary Hash   ──► PCR1 / Hardware Report         │
│  3. Role / Identity    ──► PCR2 / OIDC Claims             │
│                                                          │
│  [ Signed Attestation Document ] (Attested Enclave Key)  │
└────────────────────────┬─────────────────────────────────┘
                         │
                         ▼
┌──────────────────────────────────────────────────────────┐
│                    Cloud KMS (AWS/GCP)                   │
│                                                          │
│  1. Verify Attestation Document Signature via Root CA     │
│  2. Validate PCR0/PCR1 against Authorized Measurement    │
│  3. Release Decryption Keys for Telemetry & Learner Keys │
└──────────────────────────────────────────────────────────┘
```

#### AWS Nitro Enclaves Attestation Protocol (NSM & KMS Integration)
1. **Enclave Booting & PCR Calculation**: When an enclave is built from an Enclave Image Format (`.eif`) file, the Nitro Hypervisor calculates cryptographic hashes and populates the Platform Configuration Registers (PCRs):
   - **PCR0**: SHA-384 hash of the enclave image file (`.eif` header, kernel, ramdisk, and application code).
   - **PCR1**: SHA-384 hash of the OS kernel and bootstrap code.
   - **PCR2**: SHA-384 hash of the application software and libraries.
   - **PCR3**: SHA-384 hash of the IAM role attached to the parent instance.
   - **PCR4**: SHA-384 hash of the parent instance ID.
2. **NSM Attestation Document**: The application inside the enclave calls the NSM device `/dev/nsm` using `ioctl` to request an attestation document. The enclave passes an **Attested Enclave Key (AEK)** public key generated in memory.
3. **KMS Decryption Key Release**: The enclave sends an encrypted ciphertext payload (containing telemetry encryption keys) alongside the NSM attestation document to AWS KMS. AWS KMS evaluates its Key Policy:
   ```json
   {
     "Sid": "AllowEnclaveDecryptionOnly",
     "Effect": "Allow",
     "Principal": {"AWS": "arn:aws:iam::123456789012:role/LearnerScoringRole"},
     "Action": "kms:Decrypt",
     "Resource": "*",
     "Condition": {
       "StringEquals": {
         "kms:RecipientProperties:PCR0": "a1b2c3d4...[exact_eif_hash]",
         "kms:RecipientProperties:PCR3": "f9e8d7c6...[exact_iam_role_hash]"
       }
     }
   }
   ```
4. **Key Delivery**: KMS verifies the AWS Nitro Root CA signature on the attestation document. If PCR0 matches the policy, KMS encrypts the requested Data Encryption Key (DEK) under the enclave's AEK public key and returns it. Only code inside that exact enclave image can decrypt the DEK.

---

### 1.3 Threat Model & Privacy Guarantees

#### Threat Vector Matrix & Mitigations

| Threat Vector | Attack Path | Enclave Hardware Mitigation | Architectural Guarantee |
| :--- | :--- | :--- | :--- |
| **Rogue Host Admin / Cloud Provider** | Root user on host EC2/GVM attempts memory dump (`gcore`, `/dev/mem`) to read cognitive telemetry. | Hardware memory encryption (AMD SEV-SNP AES keys held by hardware CPU, invisible to host). Nitro hypervisor blocks memory mapping to enclave region. | Host inspection returns ciphertext garbage. Learner interaction logs remain strictly private. |
| **Side-Channel & Cache Attacks** | Host OS observes cache access patterns, execution timing, or branch predictor states to infer user answers. | AES-NI memory isolation, flush-on-context-switch, constant-time execution algorithms inside ZKP circuits. | Telemetry processing algorithms are implemented in constant-time code; ZKP circuit execution prevents timing leaks. |
| **Enclave Image Compromise** | Malicious developer attempts to inject backdoor code into enclave container to output raw test answers. | Attestation PCR0 measurement changes immediately if a single bit of the `.eif` / container changes. | KMS denies key release because PCR0 hash fails to match the authorized policy registered on KMS. |
| **Network Eavesdropping** | Attacker intercepts data in transit between mobile app / browser client and cloud backend. | Client-to-Enclave TLS 1.3 session termination directly inside the enclave using Ephemeral Diffie-Hellman (ECDHE). | End-to-end encryption from user device to enclave memory; host OS only relays raw `vsock` ciphertext packets. |
| **Transient Memory Leakage** | Memory pages left behind after evaluation session finishes. | Dynamic zeroization of enclave RAM upon session termination; destruction of ephemeral AEK keys. | Zero persistent storage inside Nitro Enclaves; memory is completely cleared on enclave teardown. |

---

## Section 2: Zero-Knowledge Proof (ZKP) Protocols, Circuits & Telemetry Pipeline

### 2.1 Protocol Matrix: Groth16 vs. PLONK/Honk vs. STARKs vs. zkVMs (SP1/RISC Zero)

| Metric / Property | Groth16 | PLONK / Honk (Barretenberg) | STARKs (STARKWARE / Winterfell) | zkVM (SP1 / RISC Zero) |
| :--- | :--- | :--- | :--- | :--- |
| **Proof Generation Time (Prover)** | **Fastest** (~0.5s - 1.5s for 100k constraints). | **Fast** (~1.0s - 2.5s with custom gates & Plookup). | **Medium** (~2s - 5s, optimized for parallel execution). | **Slower** (~5s - 20s for general Rust code execution). |
| **Proof Verification Time** | **< 2 ms** (Constant 3 pairing operations). | **~5 ms** (Constant polynomial evaluations). | **10 ms - 50 ms** (Logarithmic with degree). | **~10 ms** (when wrapped in SNARK recursion). |
| **Proof Size** | **128 bytes** (Constant 3 group elements). | **~500 B - 1 KB** (Succinct). | **40 KB - 100 KB** (Sub-linear, larger footprint). | **~1 KB - 25 KB** (Recursive SNARK wrapper). |
| **Trusted Setup** | **Per-Circuit Trusted Setup** (Requires Phase 1 & Phase 2 Ceremony per circuit change). | **Universal Setup** (Single Powers of Tau ceremony for all circuits up to size $2^n$). | **Transparent** (Zero trusted setup; relies solely on cryptographic hashes). | **Universal / Transparent** (Depends on underlying recursive SNARK/STARK backend). |
| **Quantum Resistance** | ❌ No (Elliptic Curve Discrete Logarithm problem). | ❌ No (Pairing-based KZG commitments). | ✅ **Yes** (Hash-based / FRI protocol). | Dependent on backend (STARK core is quantum-safe). |
| **DSL / Language Support** | Circom, SnarkJS, Gnark. | **Noir**, Circom, Halo2. | Cairo, Rescue-STARK. | **Standard Rust** (compiles to RISC-V ELF). |
| **Expressiveness for Telemetry** | Low (Arithmetic circuits over R1CS; complex control flow requires heavy constraints). | Medium-High (Custom gates, lookup tables for non-linear functions like sigmoid, math functions). | High (Algebraic Intermediate Representation - AIR). | **Highest** (Arbitrary Rust code, loops, data structures, floating-point emulations). |
| **Recommendation for Platform** | **On-Chain Settlement / Minting** (Lowest verification gas). | **Primary Skill Mastery Micro-Proofs (Noir)**. | **Large Batch Assessment Rollups**. | **Complex Telemetry Scoring Engine Aggregation**. |

---

### 2.2 ZKP Circuit Framework Selection: Noir vs. Circom vs. SP1 zkVM

#### 1. Noir (Aztec Domain Specific Language) — *Primary Choice for Skill Micro-Proofs*
- **Syntax & Safety**: High-level, Rust-inspired syntax with native support for safe types, modular structs, and functions.
- **Backend Independence**: Compiles to Abstract Circuit Intermediate Representation (ACIR), allowing compilation to Barretenberg (Honk/PLONK) or Halo2 backends without rewriting circuit code.
- **Lookup Tables**: Native Plookup support allows non-linear cognitive telemetry operations (e.g., exponential decay lookup tables, log-likelihood calculations) to run in $O(1)$ constraints.
- **Sample Noir Micro-Proof Circuit**:
  ```rust
  // skill_mastery_proof/src/main.nr
  use dep::std;

  fn main(
      // Private Inputs (Witnesses - Telemetry & Interaction Logs)
      raw_telemetry_hash: Field,
      interaction_response_times: [u32; 5],
      correct_answer_mask: [u8; 5],
      learner_private_key: Field,
      
      // Public Inputs (Bound to Skill Vault Verification)
      skill_node_id: pub Field,
      required_mastery_threshold: pub u32,
      calculated_mastery_score: pub u32,
      learner_public_key: pub Field,
      timestamp: pub u64
  ) {
      // 1. Verify Public Key derivation from Private Key
      let derived_pub_key = std::scalar_mul::fixed_base(learner_private_key);
      assert(derived_pub_key.x == learner_public_key);

      // 2. Validate Telemetry Hash Consistency
      let computed_telemetry_hash = std::hash::pedersen_hash([
          interaction_response_times[0] as Field,
          interaction_response_times[1] as Field,
          interaction_response_times[2] as Field,
          interaction_response_times[3] as Field,
          interaction_response_times[4] as Field
      ]);
      assert(computed_telemetry_hash == raw_telemetry_hash);

      // 3. Compute Score with Friction & Correctness Logic
      let mut total_score: u32 = 0;
      for i in 0..5 {
          // Response time friction penalty (e.g., if response time < 2s, flag potential guessing/botting)
          let time_valid = interaction_response_times[i] >= 2;
          if time_valid & (correct_answer_mask[i] == 1) {
              total_score += 20;
          }
      }

      // 4. Assert Mastery Threshold Criteria
      assert(total_score == calculated_mastery_score);
      assert(calculated_mastery_score >= required_mastery_threshold);
  }
  ```

#### 2. Circom (Iden3) — *Secondary Choice for Low-Level Optimized Verifier Contracts*
- **Characteristics**: R1CS-based low-level language. Extremely efficient for Groth16 provers but requires manual constraint tracking, manual bit-decomposition, and complex setup ceremonies.
- **Role in Platform**: Used if on-chain verification gas on Ethereum mainnet/EVM L2s must be strictly minimized under 200,000 gas.

#### 3. SP1 / RISC Zero (zkVM) — *Secondary Choice for Complex LLM Telemetry Scoring*
- **Characteristics**: Proves the execution of arbitrary RISC-V binaries written in standard Rust.
- **Role in Platform**: When cognitive telemetry includes high-dimensional vector embeddings, semantic distance calculations, or multi-turn Socratic interaction trees, writing explicit R1CS/Noir circuits becomes impractical. SP1 executes the full Rust scoring engine and emits a succinct ZK proof of correct score calculation.

---

### 2.3 Enclave-to-ZKP Telemetry Processing Pipeline

```
┌─────────────────────────────────────────────────────────────────────────┐
│                           Client (Learner Device)                       │
│  - Captures raw biometrics, keystrokes, prompt responses, audio streams │
└────────────────────────────────────┬────────────────────────────────────┘
                                     │ Encrypted TLS 1.3 (attestation-bound PKI)
                                     ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                        Secure Cloud Enclave (SCE)                       │
│                                                                         │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │ 1. Telemetry Ingestion & De-anonymization                          │  │
│  │    - Receives raw telemetry inside encrypted enclave RAM          │  │
│  └─────────────────────────────────┬─────────────────────────────────┘  │
│                                    │                                    │
│                                    ▼                                    │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │ 2. Multi-Agent Socratic Scoring Engine                            │  │
│  │    - Computes mastery score $M_0$, friction metric, and confidence │  │
│  └─────────────────────────────────┬─────────────────────────────────┘  │
│                                    │                                    │
│                                    ▼                                    │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │ 3. ZKP Witness Generator & Prover (Noir / Barretenberg)           │  │
│  │    - Private Witness $w = \{ \text{telemetry}, \text{raw\_responses}, \text{secret\_key} \}$  │
│  │    - Public Statement $x = \{ \text{skill\_id}, M_0, \text{pub\_key}, \text{timestamp} \}$      │
│  │    - Generates Succinct ZKP Proof $\pi$                           │  │
│  └─────────────────────────────────┬─────────────────────────────────┘  │
│                                    │                                    │
│                                    ▼                                    │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │ 4. Enclave Signature & Export                                     │  │
│  │    - Signs tuple $(x, \pi)$ using Attested Enclave Key (AEK)      │  │
│  └─────────────────────────────────┬─────────────────────────────────┘  │
└────────────────────────────────────┼────────────────────────────────────┘
                                     │ Export $(x, \pi, \text{AEK\_Sig})$
                                     ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                            Public Skill Vault                           │
│  - On-Chain / Decentralized Verifier Contract validates $\pi$ and AEK   │
│  - Stores updated verified mastery state without raw interaction logs   │
└─────────────────────────────────────────────────────────────────────────┘
```

#### Step-by-Step Data Flow:
1. **Telemetry Capture & Transport**: Learner device initiates an TLS 1.3 session directly with the Enclave endpoint. The client verifies the Enclave's Attestation Certificate before transmitting raw cognitive telemetry (response latency, prompt attempts, biometric stability, code edits).
2. **Enclave Scoring & Multi-Agent Verification**: The enclave's internal scoring engine (orchestrated by the System 2 Director RL Agent) calculates the raw score $M_0$ and evaluates epistemic validity.
3. **Witness Construction**: The enclave constructs the private witness vector $w$ containing all raw telemetry data, while defining the public statement vector $x = (\text{skill\_node\_id}, \text{learner\_pubkey}, M_0, \text{epoch\_timestamp})$.
4. **ZKP Proof Generation**: Noir's `barretenberg` prover runs inside the enclave memory, executing $O(N)$ polynomial operations to generate proof $\pi$.
5. **Enclave Attestation Seal**: The enclave signs $(x, \pi)$ with its hardware-attested private key. This double-guarantees that:
   - The proof was generated by a valid, unmodified ZKP circuit.
   - The input data was processed inside a verified Secure Cloud Enclave.
6. **Public Skill Vault Publishing**: The payload $(x, \pi)$ is submitted to the Skill Vault smart contract or distributed ledger. The public verifier verifies $\text{Verify}(\pi, x) \rightarrow \text{TRUE}$ in $<5\text{ ms}$, registering the skill node credential without ever writing raw telemetry to disk or cloud storage.

---

## Section 3: Cryptographic Half-Life & Temporal Decay Model

### 3.1 Mathematical Decay Formulations

Human memory decay follows a modified non-linear retention curve. We adapt the **Ebbinghaus Forgetting Curve** by parameterizing it with **Cognitive Friction ($F$)**, **Skill Stability ($S$)**, **Node Difficulty ($D$)**, and **Reinforcement Recency ($R$)**.

#### Primary Retention Function
The effective mastery score $M(t)$ at time $t$ (where $\Delta t = t - t_{\text{last\_verified}}$ measured in days) is defined as:

$$M(t) = M_0 \cdot \exp\left( -\left( \frac{\Delta t}{S \cdot D \cdot R} \right)^\alpha \right)$$

Where:
- $M_0 \in [0.0, 1.0]$: Initial verified mastery score generated by the ZKP proof.
- $\Delta t \ge 0$: Elapsed time in days since the last successful ZKP verification event.
- $S \in [1.0, 365.0]$: **Skill Stability Index** (base retention half-life in days). Increases exponentially with successive successful re-verifications:
  $$S_{k+1} = S_k \cdot \left( 1 + \gamma \cdot \ln(1 + N_{\text{passes}}) \cdot F_{\text{avg}} \right)$$
  *(where $\gamma \approx 0.45$ is the memory consolidation coefficient, $N_{\text{passes}}$ is total past successful verifications, and $F_{\text{avg}}$ is historical cognitive friction).*
- $D \in [0.5, 2.0]$: **Skill Difficulty Factor**. Foundational/abstract skills (e.g., Quantum Computing, Real Analysis) have lower $D$ values (decay faster), whereas simple procedural skills have higher $D$.
- $R \in [0.8, 1.5]$: **Recency Reinforcement Multiplier**, derived from recent related practice across linked nodes in the Ontology Embedding space:
  $$R = 1.0 + \sum_{j \in \text{Neighbors}} w_{ij} \cdot M_j(t) \cdot \text{Sim}(v_i, v_j)$$
- $\alpha \in [0.5, 1.0]$: **Memory Volatility Constant** (default $\alpha = 0.65$ to capture rapid initial decay followed by long-tail memory residual).

#### Cryptographic Half-Life ($T_{1/2}$)
The Half-Life $T_{1/2}$ represents the exact time delta (in days) required for effective mastery to decay to $50\%$ of its initial value ($M(T_{1/2}) = 0.5 \cdot M_0$):

$$0.5 = \exp\left( -\left( \frac{T_{1/2}}{S \cdot D \cdot R} \right)^\alpha \right)$$

$$\ln(0.5) = -\left( \frac{T_{1/2}}{S \cdot D \cdot R} \right)^\alpha \implies \ln(2) = \left( \frac{T_{1/2}}{S \cdot D \cdot R} \right)^\alpha$$

$$T_{1/2} = S \cdot D \cdot R \cdot \left( \ln 2 \right)^{\frac{1}{\alpha}}$$

---

### 3.2 Threshold Trigger Mechanics & Micro-Friction UX

```
  Mastery Score M(t)
   1.0 ──┐ (Initial Verification M_0)
         │\
   0.85  │ \ ── Dynamic Maintenance Zone (No Intervention Required)
         │  \
   0.70 ─┼───\──► [ WARNING THRESHOLD ] ──► Queue Micro-Refresher in App
         │    \
   0.50 ─┼─────\─► [ CRITICAL THRESHOLD ] ─► Trigger Push Notification Pop-Quiz
         │      \
   0.30 ─┼───────\► [ RE-ATTESTATION REQ ] ──► Prerequisite Locked for Advanced Nodes
         └────────┴──────────────────────────────────────────────────────► Time (Days)
```

#### State Transition & Intervention Protocol:

1. **Active Maintenance Zone ($M(t) \ge 0.70 \cdot M_0$)**:
   - Status: **HEALTHY**. No user intervention required.
   - Skill Vault state returns full credential weight to employer queries.

2. **Warning Threshold ($0.50 \cdot M_0 \le M(t) < 0.70 \cdot M_0$)**:
   - Status: **DECAYING**.
   - Trigger: Background scheduler flags skill node in user's state context.
   - Action: Passive micro-refresher card added to the next active Socratic session.

3. **Critical Threshold ($0.30 \cdot M_0 \le M(t) < 0.50 \cdot M_0$)**:
   - Status: **CRITICAL_DECAY**.
   - Trigger: Automated Push Notification Engine schedules a **3-Minute Pop-Quiz**.
   - **Pop-Quiz UX Workflow**:
     - Push Notification: *"Your React Architecture credential has dropped to 48% stability. Complete a 3-minute Socratic scenario to restore full attestation."*
     - User launches app: Presented with 1 high-friction Socratic scenario generated by Tutor Agent.
     - Enclave processes pop-quiz telemetry: If user demonstrates active recall, a new ZKP micro-proof $\pi_{\text{refresh}}$ is generated, resetting $t_{\text{last\_verified}} = t_{\text{current}}$ and increasing stability $S$.

4. **Stale / Revoked Threshold ($M(t) < 0.30 \cdot M_0$)**:
   - Status: **EXPIRED**.
   - Action: Credential status transitions to `EXPIRED` in the public Skill Vault until full Feynman Protocol or assessment is re-taken.

---

### 3.3 Prerequisite Gating Logic

When a learner attempts to access an advanced node $N_{\text{target}}$ in the curriculum graph, the system queries the decay state of all direct prerequisite child nodes $P \in \text{Parents}(N_{\text{target}})$.

```
                      ┌──────────────────────┐
                      │ Advanced Node:       │
                      │ Microservices Design │
                      └──────────┬───────────┘
                                 │
                 ┌───────────────┴───────────────┐
                 │  Prerequisite Check Engine    │
                 └───────────────┬───────────────┘
                                 │
        ┌────────────────────────┴────────────────────────┐
        ▼                                                 ▼
┌────────────────────────┐                       ┌────────────────────────┐
│ Prerequisite Node A:   │                       │ Prerequisite Node B:   │
│ REST API Design        │                       │ Distributed Databases  │
│ M_A(t) = 0.82 >= 0.75  │                       │ M_B(t) = 0.45 < 0.75   │
│ Status: PASSED         │                       │ Status: FAILED (STALE) │
└────────────────────────┘                       └───────────┬────────────┘
                                                             │
                                                             ▼
                                                 ┌────────────────────────┐
                                                 │ GATING ACTION:         │
                                                 │ Lock Advanced Node.    │
                                                 │ Launch 5-Min Refresher │
                                                 │ for Distributed DBs.   │
                                                 └────────────────────────┘
```

#### Formal Gating Algorithm:
$$Gated(N_{\text{target}}) = \begin{cases} 
\text{UNLOCKED}, & \text{if } \forall P_k \in \text{Parents}(N_{\text{target}}), \, M_{P_k}(t) \ge \theta_{\text{prereq}} \\
\text{LOCKED}, & \text{otherwise}
\end{cases}$$

Where $\theta_{\text{prereq}} = 0.75$ (default threshold).  
If $Gated(N_{\text{target}}) = \text{LOCKED}$, the learning engine automatically prepends a **5-Minute Socratic Refresher Module** for the decayed prerequisite node $P_k$ before granting access to $N_{\text{target}}$.

---

### 3.4 Stateful ZKP Credential Updating & Recursive Proof Chaining

To update a credential in the public Skill Vault without re-exposing past historical telemetry or accumulating infinite proof history on-chain, the system uses **Recursive ZKP Chaining (Folding Schemes / Nova)**.

```
 [ Initial Proof π_0 ] ──► (M_0 at t_0)
         │
         ▼
 [ State Update Circuit ] ──► Input: (π_k-1, New Telemetry, Δt)
         │
         ▼
 [ Folded Proof π_k ]   ──► Certifies: M_k at t_k using Nova / Supernova Folding
```

#### Recursive Proof Update Architecture:
1. **Initial Credential Creation**:
   - Proof $\pi_0$ certifies $M_0$ at $t_0$ with state commitment $C_0 = \text{PoseidonHash}(\text{SkillID}, \text{LearnerPubkey}, M_0, t_0)$.
2. **Incremental Re-Verification**:
   - When a pop-quiz or refresher is passed at time $t_k$, the Enclave ZKP Circuit takes as private inputs:
     - The previous state commitment $C_{k-1}$ and proof $\pi_{k-1}$.
     - The new raw telemetry and elapsed time $\Delta t$.
   - The circuit verifies $\pi_{k-1}$ recursively inside the circuit, calculates the updated stability $S_k$ and new score $M_k(t_k)$, and outputs a new unified state commitment $C_k = \text{PoseidonHash}(\text{SkillID}, \text{LearnerPubkey}, M_k, t_k)$.
3. **Public Skill Vault Update**:
   - Only the latest recursive proof $\pi_k$ and commitment $C_k$ are stored in the Skill Vault.
   - Verification cost remains constant $O(1)$ regardless of how many times the learner has re-verified their skill over a 10-year period.

---

## Section 4: Recommended System Architecture & Implementation Roadmap

### 4.1 Recommended Tech Stack Choices

| Subsystem | Recommended Technology | Rationale |
| :--- | :--- | :--- |
| **Secure Cloud Enclave Layer** | **AWS Nitro Enclaves** (for core scoring) + **GCP Confidential Space** (for batch model fine-tuning). | AWS Nitro provides lowest latency (<2% overhead) and tightest KMS attestation integration (`kms:RecipientProperties:PCR0`). GCP Confidential Space handles containerized batch workloads. |
| **ZKP Circuit DSL** | **Noir DSL** (Aztec Protocol). | High-level Rust-like syntax, ACIR target-independence, native lookup tables for non-linear decay math, excellent developer ergonomics. |
| **ZKP Prover Backend** | **Barretenberg (Honk/PLONK)**. | Fast proof generation (~1s), universal setup (Powers of Tau), succinct proof sizes (~500B), fast verification (<5ms). |
| **Complex Telemetry Aggregator** | **SP1 zkVM** (Succinct Labs). | For multi-turn conversational Socratic evaluation logic where writing pure R1CS circuits is unmaintainable. |
| **Skill Vault / Ledger** | **EVM L2 (Arbitrum / Base) + On-Chain Noir Verifier Contract** or **Decentralized Storage (Arweave/Ceramic)**. | Enables low-cost, instant verification of micro-proofs by prospective employers. |

---

### 4.2 End-to-End System Interaction Architecture

```
┌──────────────────────────────────────────────────────────────────────────────────┐
│                                   LEARNER APP                                    │
│  - Mobile / Web Client with TLS 1.3 Attested Enclave Session                      │
└────────────────────────────────────────┬─────────────────────────────────────────┘
                                         │
                                         ▼
┌──────────────────────────────────────────────────────────────────────────────────┐
│                             AWS NITRO ENCLAVE SANDBOX                            │
│                                                                                  │
│   ┌──────────────────────────────────────────────────────────────────────────┐   │
│   │                        1. Telemetry Ingestion Buffer                     │   │
│   └────────────────────────────────────┬─────────────────────────────────────┘   │
│                                        │                                         │
│                                        ▼                                         │
│   ┌──────────────────────────────────────────────────────────────────────────┐   │
│   │               2. Socratic Scoring & Decay Math Engine                    │   │
│   │   - Calculates M_0, Stability S, Difficulty D, Recency R, and M(t)      │   │
│   └────────────────────────────────────┬─────────────────────────────────────┘   │
│                                        │                                         │
│                                        ▼                                         │
│   ┌──────────────────────────────────────────────────────────────────────────┐   │
│   │                 3. Noir ZKP Circuit & Prover (Barretenberg)              │   │
│   │   - Input: Private Telemetry Witness                                      │   │
│   │   - Output: Micro-Proof π + Public Commitment C                          │   │
│   └────────────────────────────────────┬─────────────────────────────────────┘   │
│                                        │                                         │
│                                        ▼                                         │
│   ┌──────────────────────────────────────────────────────────────────────────┐   │
│   │                4. NSM Attestation Signing (PCR0 - PCR3)                  │   │
│   └────────────────────────────────────┬─────────────────────────────────────┘   │
└────────────────────────────────────────┼─────────────────────────────────────────┘
                                         │
                                         ▼
┌──────────────────────────────────────────────────────────────────────────────────┐
│                                PUBLIC SKILL VAULT                                │
│   - Stores (SkillNodeID, LearnerPubKey, Commitment C, Proof π, Timestamp)        │
│   - Employer Query Engine verifies proof π in <5ms without seeing raw logs       │
└──────────────────────────────────────────────────────────────────────────────────┘
```

---

## Section 5: Verification & Testing Strategy

### 5.1 Verification Test Cases

1. **Enclave Attestation Test**:
   - **Command**: Build `.eif` image, deploy to AWS EC2 Nitro instance, call `/dev/nsm` to retrieve attestation document.
   - **Check**: Verify PCR0 hash matches local build digest; verify AWS KMS releases data key only when PCR0 matches policy.

2. **ZKP Circuit Verification Test**:
   - **Command**: Compile Noir circuit using `nargo compile`, execute `nargo prove` inside enclave memory, execute `nargo verify`.
   - **Check**: Verification must succeed in $< 5\text{ ms}$ for valid telemetry; proof generation time must complete in $< 2.5\text{ s}$; invalid raw telemetry must fail constraint assertion.

3. **Temporal Decay Math Accuracy Test**:
   - **Test Suite**: Run unit tests on $M(t)$ calculation across $\Delta t \in [0, 365]$ days.
   - **Check**: Ensure $M(T_{1/2}) = 0.50 \cdot M_0 \pm 0.001$; verify prerequisite gating triggers when $M(t) < 0.75$.

---

## Conclusion & Next Steps

This research establishes the complete technical foundation for privacy-preserving, mathematically verifiable human capital credentials:
- **AWS Nitro Enclaves** provide un-hackable execution boundaries for raw telemetry.
- **Noir / Barretenberg ZKP circuits** convert private cognitive interactions into succinct public micro-proofs.
- **Parametric Temporal Decay equations** ensure credentials reflect active skill competence rather than static historical degrees.

These findings directly feed into the overall system architecture, informing the Multi-Agent Engine (Explorer 2) and the Ontology & Evaluation Matrix (Explorer 3).
