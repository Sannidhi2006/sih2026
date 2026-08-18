# Context — TASK-001 Polyglot Monorepo Scaffolding

## Task Overview
We are executing TASK-001 (Phase 1 Sprint 1) for the Self-Sovereign Socratic Engine.
The goal is to scaffold the foundational polyglot monorepo structure spanning Python, Rust, Cairo 1.0, and Terraform.

## Key Requirements & Acceptance Criteria
1. Foundational directory layout for Python, Rust, Cairo 1.0, and Terraform.
2. Package manifests (`Cargo.toml` for Rust, `Scarb.toml` for Cairo, `__init__.py` for Python).
3. `scripts/verify_scaffold.py` created and successfully asserts existence of all scaffolding directories.
4. `cargo metadata` parses Rust workspace/packages without errors.
5. `scarb metadata` parses Cairo packages without errors.
6. Python packages are valid Python modules.
7. Project governance documentation synchronized: PRD.md, TRD.md, architecture.md, ToDo.md, Roadmap.md, State.md, context.md.

## Hard Architectural Boundaries & Rules
- Do NOT cheat or use dummy/facade implementations.
- Maintain consistency with existing architecture decisions (Stwo M31 Circle STARKs, SEV-SNP Confidential Space, GCP GPU pools, LangGraph dialogue state).
- Strict Zero Tolerance for integrity violations.
- Dispatch-only orchestrator: delegate all code changes, test executions, and audits to subagents.
