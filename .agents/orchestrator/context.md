# Active Context & Decision Log

## Overview
Executing the comprehensive system architecture and product strategy review for Smart India Hackathon (SIH) submission v1.7.0.

## Key Directives
- Pure research/design phase (0% code, 100% specification completeness).
- 25 proposed architectural improvements must be independently validated.
- All 7 core project documents (`PRD.md`, `TRD.md`, `architecture.md`, `Roadmap.md`, `State.md`, `context.md`, `review_analysis.md`) must be updated.
- Create `validation_report.md` in project root.
- Strict consistency, mathematical correctness, and SIH readiness.

## Decisive Architectural Pillars for v1.7.0
1. Hardware TEE: n2d-standard-16 (64 GB) OR 14B/32B compressed models in 32 GB TEE.
2. ZKP Substrate: Stwo M31 Circle STARK only (deprecate Nexus zkVM).
3. Private Retrieval: TEE-ORAM (Path-ORAM/Ring-ORAM) replacing FHE-based SealPIR/OnionPIR.
4. Speculative Decoding: MTP & N-gram prompt lookup decoding natively in vLLM.
5. Hyperbolic Embeddings: Poincaré disk adaptation layer for RaBitQ vector quantization.
6. Decentralized RL: Bittensor Subnet 59 (Agent Arena) or offline RL, NOT Subnet 42 (Masa data scraping).
7. DPI Integration: B2B university white-label portal for ABC/APAAR integration.
8. Monetization: Web2.5 fiat API pricing with backend SKP tokenomics.
9. Security: CET Shadow Stacks + SMT disablement for StackWarp (CVE-2025-29943).
10. RepOps: Gensyn Verde deterministic execution library mandate across nodes.
11. DigiLocker: 700M+ user metric + API Setu async webhooks.
