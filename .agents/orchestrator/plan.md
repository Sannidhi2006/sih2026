# Execution Plan - Next.js Production Frontend

## Objective
Build a complete, production-ready Next.js frontend with Tailwind CSS v3 + next-themes, Framer Motion, Learner Socratic Chat, Capability Evidence Skill Graph (10+ nodes), Employer Semantic Search (3+ candidates), Glassmorphic Decay Pop-Quiz drawer, passing build and lint, and governance document synchronization.

## Phase Breakdown

### Phase 1: Exploration & Blueprinting (M1)
- Dispatch 3 Explorers:
  1. `explorer_frontend_arch`: Next.js App Router layout, dependencies (`next-themes`, `framer-motion`, `lucide-react`, `tailwind-merge`, `clsx`, `canvas-confetti`), Tailwind theme setup (Light, Dark, Solarized, Tokyo Night), component tree.
  2. `explorer_frontend_ux`: Socratic chat UX (thinking skeleton, simulated streaming generator, animated canvas/SVG audio visualizer, Feynman mode), Capability graph (interactive SVG network of 10+ nodes with physics/connections and modal for 7 evidence vectors), Decay Pop-Quiz drawer.
  3. `explorer_frontend_employer_gov`: Employer semantic search interface design, candidate card schema with 3 detailed candidates, and governance document update specifications for PRD, TRD, architecture, ToDo, Roadmap, State, and context.

### Phase 2: Implementation & Codebase Construction (M2)
- Worker `worker_frontend_scaffold_impl`: Initialize frontend project in `frontend/`, configure `package.json`, `tailwind.config.js`, `postcss.config.js`, `tsconfig.json`, `next.config.js`, global CSS with CSS variables for themes, ThemeProvider, layout, header/navbar with theme dropdown, navigation links, and shared component primitives.
- Worker `worker_frontend_flows`: Implement Socratic Chat page/components, Skill Graph page/components, Employer Search page/components, Decay Pop-Quiz slide-over drawer, rich mock data repositories.
- Worker `worker_frontend_build_and_gov`: Run `npm install`, execute `npm run build` and `npm run lint`, fix any issues, and synchronize all 6 governance docs at root (`PRD.md`, `TRD.md`, `architecture.md`, `ToDo.md`, `Roadmap.md`, `State.md`, `context.md`).

### Phase 3: Review, Challenge & Forensic Integrity Audit (M3)
- 2 Reviewers: UI/UX design quality review + Code quality and architecture review.
- 2 Challengers: Build & lint verification + Interactive feature & edge case verification.
- 1 Forensic Auditor: Deep forensic integrity audit ensuring genuine code and no bypasses.

### Phase 4: Gate Synthesis & Victory Handoff (M4)
- Synthesize all reports, verify clean audit and passing checks, write `handoff.md`, and report victory.
