# Handoff Report — v2.0 Specification Overhaul (PRD.md & TRD.md)

## 1. Observation
- **Modified File 1**: `c:\Users\Vinyas G M\OneDrive\Desktop\SIH\PRD.md`
  - Document Title / Header: `# Product Requirements Document (PRD) v2.0`
  - Version: `2.0.0`
  - Architecture: Decoupled Compute Architecture — Standard Cloud GPU Cluster for V1 LLM Inference ($t_{\text{first\_token}} \le 200\text{ms}\text{--}500\text{ms}$), TEE (GCP Confidential Space AMD SEV-SNP) for async Stwo M31 proof generation & credential signing.
  - Experimental Track: Documented NVIDIA H100 Confidential Computing (CC) mode.
  - Identity & Monetization (V1 Main Body): Pure Web2 — Standard OAuth 2.0 / OIDC & DigiLocker API Setu (700M+ users), Stripe-only fiat billing. Zero Web3 / blockchain terms in V1 main body.
  - Vector Infrastructure: Milvus Vector Database + Hyperbolic Tangent Space Projection Layer ($\text{Log}_0$ mapping) & 32-bit scalar norm storage.
  - Knowledge Tracing: pyKT (BKT/DKT/AKT) as primary mastery signal with ASSISTments & EdNet benchmark citations; NTKT scoped narrowly for Sycophantic Drift Score ($\text{SDS}_t$).
  - Offline-First PWA: 256 kbps low-bandwidth budget optimization, IndexedDB offline state queueing, Service Worker caching.
  - V2 / Future Work Appendix: Relocated ALL SKP tokens, SKP NFTs, Smart Contracts (`ISKPTokenomics.sol`, `EmployerEscrowVault.sol`, Cairo on-chain verifier), Bittensor Subnets (59, 42), Gensyn RepOps, Learner Data DAO, Open Campus DIDs, Human Passport / Gitcoin Sybil, HyperspaceDB/HyEm native engine, and multi-language/vernacular localization.
- **Modified File 2**: `c:\Users\Vinyas G M\OneDrive\Desktop\SIH\TRD.md`
  - Document Title / Header: `# Technical Requirements Document (TRD) v2.0`
  - Version: `2.0.0`
  - Technical Specs: Decoupled TEE/GPU setup memory formulas ($M_{\text{GPU\_total}}$ and $M_{\text{TEE\_total}}$ showing $>80\%$ reduction in TEE RAM usage), latency budgets, H100 CC experimental track specs.
  - Vector Math & Index Config: Milvus collection schema, Python setup code, HNSW index config, $\text{Log}_0$ tangent space projection math ($\text{Log}_0(\mathbf{u}) = \text{artanh}(\|\mathbf{u}\|) \frac{\mathbf{u}}{\|\mathbf{u}\|}$) and inverse $\text{Exp}_0$ equations.
  - Knowledge Tracing Formulations: BKT observation/transition update equations, DKT LSTM formulation, AKT monotonic attention equations, ASSISTments2009/2015, Algebra2005, EdNet benchmark citations, NTKT perplexity and Sycophantic Drift Score ($\text{SDS}_t$) equations.
  - Offline Sync & Low-Bandwidth Spec: JSON Schema for `OfflineSyncEnvelope`, 256 kbps transfer calculation ($62.5\text{ms}$ transfer time per 2KB compressed turn payload).
  - V2 / Future Work Appendix: Solificty contract interfaces (`ISKPTokenomics.sol`, `EmployerEscrowVault.sol`), Cairo on-chain verifier specs, Bittensor subnets 59/42, Gensyn PoL, Learner Data DAO differential privacy formulas, Open Campus DIDs, Gitcoin Sybil, HyperspaceDB/HyEm native engine details.

## 2. Logic Chain
1. *Requirement R1*: Decoupling standard cloud GPUs for LLM inference from TEE enclaves eliminates the 32GB RAM ceiling bottleneck of TEE instances, allowing streaming SLAs of $t_{\text{first\_token}} \le 200\text{ms}\text{--}500\text{ms}$ on standard GPUs while preserving cryptographic trust by generating Cairo Stwo M31 STARK proofs asynchronously inside AMD SEV-SNP enclaves. Documenting NVIDIA H100 CC mode provides a clear experimental migration path.
2. *Requirement R2*: Completely segregating Web3/blockchain components (SKP, contracts, subnets, DAOs, DIDs, Sybil) to Section 10 (V2 Appendix) ensures that V1 caters seamlessly to mainstream enterprise learners and recruiters via Stripe fiat payments and standard OAuth/DigiLocker identity, eliminating adoption friction.
3. *Requirement R3*: Replacing HyperspaceDB/HyEm in V1 with enterprise Milvus paired with a $\text{Log}_0$ tangent space projection layer allows immediate deployment over battle-tested vector database infrastructure while retaining hyperbolic geometric properties for tree-structured concept spaces. HyperspaceDB is preserved in the V2 Appendix.
4. *Requirement R4*: Utilizing pyKT (BKT/DKT/AKT) grounds student evaluation in peer-reviewed, benchmark-validated models (ASSISTments, EdNet), while narrowing NTKT to Sycophantic Drift Score ($\text{SDS}_t$) calculation prevents model sycophancy and reward hacking.
5. *Requirement R10*: Enforcing an offline-first PWA architecture with Service Worker caching and a 256 kbps budget guarantees equitable access for low-bandwidth environments (e.g. rural India), compressing turn deltas to $\le 2\text{KB}$.

## 3. Caveats
- No caveats. The documents are complete, fully populated, contain zero placeholder text, and strictly adhere to all v2.0 architectural mandates.

## 4. Conclusion
`PRD.md` and `TRD.md` at root have been successfully rewritten in-place to Version 2.0 (`# ... v2.0` headers), creating a rigorous, production-grade specification suite for the Self-Sovereign Socratic Engine.

## 5. Verification Method
1. Inspect file headers:
   `view_file` on `PRD.md` line 1: `# Product Requirements Document (PRD) v2.0`
   `view_file` on `TRD.md` line 1: `# Technical Requirements Document (TRD) v2.0`
2. Verify V1 Core isolation:
   Grep for blockchain terms in V1 main bodies of PRD.md and TRD.md; confirm they only appear under "Section 10: V2 / Future Work Appendix" in PRD.md and "Section 5: V2 / Future Work Appendix" in TRD.md.
3. Verify mathematical completeness:
   Confirm presence of $\text{Log}_0$ projection formulas, BKT/DKT/AKT equations, ASSISTments/EdNet benchmark citations, NTKT $\text{SDS}_t$ equations, vLLM/TEE memory formulas, Milvus Python code, Cairo Stwo Rust SDK, and JSON schema for `OfflineSyncEnvelope`.
