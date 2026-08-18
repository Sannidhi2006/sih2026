# Project: Self-Sovereign Socratic Engine - Next.js Production Frontend

## Architecture & Tech Stack
- Framework: Next.js 14.2.15 (App Router, React 18.3.1, TypeScript)
- Styling & Theming: Tailwind CSS v3 + `next-themes` (Light Ivory, Dark Obsidian, Solarized Deep Teal, Tokyo Night curated palettes)
- Animation & Motion: `framer-motion` (interactive DAG graph, slide-over drawer, thinking states, streaming transitions)
- Icons: `lucide-react`
- Audio Visualizer: Trigonometric Multi-Bar Waveform Component (`WaveformVisualizer.tsx`)
- Location: `c:\Users\Vinyas G M\OneDrive\Desktop\SIH\frontend`

## Milestones
| # | Name | Scope | Dependencies | Status |
|---|------|-------|-------------|--------|
| M1 | Multi-Agent Architecture & UX Design Exploration | Comprehensive analysis of Next.js architecture, component hierarchy, theme design tokens, Framer Motion interactions, mock data schema, and governance synchronization plan. | None | DONE |
| M2 | Frontend Implementation & Scaffolding | Construct production Next.js frontend in `frontend/`, implement all 3 core flows (Learner Chat, Capability Graph, Employer Search), Decay Pop-Quiz drawer, theme switcher, rich mock data, and update 6 governance docs. | M1 | DONE |
| M3 | Multi-Agent Review, Adversarial Challenge & Forensic Audit | Multi-agent quality gating with UI review, code review, build verification, and independent Forensic Integrity Audit verifying zero facades and clean build/lint. | M2 | DONE |
| M4 | Gate Synthesis & Victory Handoff | Synthesize verification findings, compile complete documentation, generate `handoff.md`, and notify parent agent for Victory Audit. | M3 | DONE |

## Core Flows & Interface Specifications
### 1. Learner Socratic Chat
- Real-time streaming simulation with typing indicator and multi-stage thinking skeleton loader
- Animated 16-bar audio waveform visualizer during AI speech responses with speed controls
- Timed-reflection / Feynman reverse-teaching mode trigger button & modal with PoTI telemetry scoring
- Full responsive conversation history with Socratic dialectic prompts and CAS Lean 4 / SymPy badges

### 2. Learner Capability Evidence Skill Graph
- Interactive visual DAG graph displaying >=10 capability nodes with edges (prerequisites, domain clusters)
- Interactive node expansion showing the 7 Evidence Vectors:
  1. $v_1$: Questioning
  2. $v_2$: Application
  3. $v_3$: Transfer
  4. $v_4$: Explanation
  5. $v_5$: Struggle / Failure
  6. $v_6$: Recovery
  7. $v_7$: Temporal Retention
- Verified cryptographic attestation hashes & status indicators (canonical `Demonstrated Competence`) and W3C VC JSON-LD export

### 3. Employer Semantic Search Interface
- Natural language semantic search query bar with preset filter chips and 5 threshold range sliders
- Candidate profile cards (3 rich mock profiles: Alice Chen, Bob Martinez, Elena Rostova)
- Deep capability evidence dossier inspector, living evidence subgraph, blinded struggle/recovery transcripts with TEE telemetry, and verifiable attestation seals

### 4. Micro-Interactions & Theming
- Theme switcher: Light Ivory, Dark Obsidian, Solarized Deep Teal, Tokyo Night
- Glassmorphic Decay Pop-Quiz slide-over drawer with backdrop blur and dynamic Ebbinghaus retention rebound curve chart ($\Delta S = +0.35$)
- Smooth page transitions and hover/tap micro-interactions

## Governance Synchronization
- All 6 workspace root documents (`PRD.md`, `TRD.md`, `architecture.md`, `ToDo.md`, `Roadmap.md`, `State.md`, `context.md`) fully synchronized to Version 2.1.
