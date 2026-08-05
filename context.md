# Active Project Context State

# Project Title: Self-Sovereign Socratic Engine & Human Capital Economic Protocol

**Document Version**: 1.2.0  
**Current Active Phase**: Phase 1 Initiation & Implementation Setup (Empirically Hardened Baseline)  
**Last Updated**: 2026-08-05T00:35:00Z  

---

## 1. Executive Summary & Active State

The project documentation and technical specification baseline have been updated and empirically hardened to incorporate all 6 empirical refinements identified during adversarial stress-testing. All system components adhere to four mandatory, non-negotiable architectural decisions specified by the user, augmented with rigorous mathematical and cryptographic constraints. Downstream implementation tasks must maintain strict fidelity to these hardened architectural contracts.

```
┌──────────────────────────────────────────────────────────────────────────────────────────┐
│                        MANDATORY HARDENED ARCHITECTURE BOUNDARIES                        │
├──────────────────────────┬───────────────────────────────────────────────────────────────┤
│ Enclave TEE & Binding    │ GCP Confidential Space (AMD SEV-SNP, PCR0 WIF, tee_attest_hash)│
│ Ontology Engine          │ Neo4j Hybrid DB + Custom Poincaré Cypher UDF (Float64 Norm Clip)│
│ Multi-Agent Engine       │ LangGraph Stateful Cyclic Framework + Async Double-Buffering  │
│ Zero-Knowledge Proving   │ zk-STARKs (Cairo 1.0 AIR, Felt Boolean Range Assertions)      │
│ Score Representation     │ Standardized Normalized Scale 0.0 - 1.0 (PoTI >= 0.85)        │
└──────────────────────────┴───────────────────────────────────────────────────────────────┘
```

---

## 2. Core Architectural Decisions Log

### Decision 1: Secure Cloud Enclaves & TEE Public Attestation Binding — GCP Confidential Space
- **Description**: Hardware execution sandbox running on GCP `n2d-standard-8` Confidential VMs with AMD SEV-SNP memory encryption.
- **Attestation Mechanism**: TPM 2.0 quotes validated via GCP Workload Identity Federation (WIF). Decryption keys released from GCP KMS only when `PCR0` matches authorized container digests.
- **Cryptographic Binding**: The TEE attestation digest (`tee_attestation_hash = PoseidonHash(PCR0, WIF_Token_Hash)`) is bound directly as a mandatory public input to the Cairo zk-STARK circuit, preventing offline verification decoupling.
- **Privacy Guarantee**: Zero host operator access, read-only COS filesystem, TLS 1.3 termination inside enclave RAM.

### Decision 2: Ontology Engine — Neo4j Hybrid Graph-Vector DB with Custom Poincaré UDF
- **Description**: Dual graph-vector storage engine using **Neo4j Enterprise with Vector Search**.
- **Data Model**: Maps continuous 3072-dimensional geometric vector embeddings alongside explicit Cypher graph relationships (`:PREREQUISITE_FOR`, `:MAPS_TO`).
- **Geometry & Precision**: Poincaré ball model ($\mathbb{B}^n$) for hyperbolic representation of hierarchical skill tree depth without leaf-node crowding. Search executes via a custom Neo4j Cypher APOC / Java UDF plugin enforcing **Float64 precision** and **norm clipping** ($\|\mathbf{u}\| \le 1 - 10^{-7}$) to eliminate 0% recall metric incompatibilities and floating-point division-by-zero crashes.

### Decision 3: Multi-Agent Orchestration — LangGraph Stateful Framework with Async Double-Buffering
- **Description**: Stateful cyclic graph managing turns between Learner, System 1 Socratic Tutor, System 2 Director RL Agent, and Red Team Adversary.
- **Execution Model & Double-Buffering**: LangGraph handles synchronous stateful dialogue loops with native Human-in-the-Loop (HITL) breakpoints and Redis checkpointers. Red Team critiques execute asynchronously via Redis Pub/Sub through a **stateful sliding-window double-buffered queue**, allowing System 1 to stream first tokens within the $\le 1.8\text{s}$ SLA while maintaining strict epistemic safety.

### Decision 4: Zero-Knowledge Proofs — zk-STARKs (StarkWare / Cairo 1.0) with Felt Range Hardening
- **Description**: Primary cryptographic proving system for verifiable atomic micro-proofs.
- **Circuit Safety**: Cairo 1.0 AIR program (`skill_mastery.cairo`) explicitly asserts felt boolean range bounds (`assert witness.correct_i * (1 - witness.correct_i) == 0`), closing unconstrained felt exploits.
- **Score Normalization**: All score calculations, thresholds, and Proof of Teaching Index ($\text{PoTI}$) scores are standardized to the normalized scale $[0.0, 1.0]$ across PRD, TRD, and JSON schemas.
- **Rationale**: Prioritizes post-quantum mathematical security, transparent verification (zero trusted setup ceremonies), fast execution, and high scalability for large cognitive telemetry traces.

---

## 3. Project File Artifact Index

| Relative File Path | Document Name & Purpose | State / Status |
| :--- | :--- | :--- |
| `PRD.md` | Product Requirements Document (Vision, Personas, Features F1-F7, SLAs, 6 Refinements) | `HARDENED_BASELINE` |
| `TRD.md` | Technical Requirements Document (Stack Matrix, Cairo Code, Schemas, 6 Refinements) | `HARDENED_BASELINE` |
| `architecture.md` | System Architecture Document (Diagrams, Data Flows, Specs, 6 Refinements) | `HARDENED_BASELINE` |
| `Roadmap.md` | Project Implementation Roadmap (5 Phases, Deliverables, Acceptance Tests)| `APPROVED_BASELINE` |
| `State.md` | System Readiness & Component Matrix (Subsystem Readiness Index, SRI 96%) | `ACTIVE_LOG` |
| `context.md` | Active Context State (Hardened Architectural Constraints & Directive Index) | `ACTIVE_LOG` |
| `idea.md` | Core Conceptual Narrative & Original Vision Document | `INPUT_REFERENCE` |

---

## 4. Operational Directives for Implementation Workers

1. **Strict Non-Cheating Mandate**: All future code implementations must be genuine. No dummy functions, hardcoded test results, or facade outputs will be permitted. Forensic auditing will verify all code paths.
2. **Interface & Constraint Fidelity**: Downstream code authored in `src/` must strictly match the updated JSON schemas (`micro_proof_schema.json`), GraphQL contracts (`employer_schema.graphql`), hardened Cairo program interfaces (`skill_mastery.cairo` with felt boolean assertions and `tee_attestation_hash` public inputs), and LangGraph double-buffered state schemas defined in `TRD.md` and `architecture.md`.
3. **Continuous Tracking**: `State.md` and `context.md` must be updated upon completion of every major implementation milestone.

---
*End of context.md*
