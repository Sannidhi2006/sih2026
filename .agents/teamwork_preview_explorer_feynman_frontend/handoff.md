# Handoff Report: Timed-Reflection / Timed-Feynman Mode Frontend PWA Architecture

## 1. Observation
- **Original User Request**: "Extend the existing decay pop-quiz mechanism into an explicit, optional timed-reflection / timed-Feynman mode with its own logged metric. Update both backend telemetry tracking and the PWA frontend UI to support triggering this mode. Add UI components to the PWA frontend allowing learners to explicitly trigger this timed-reflection mode." (`.agents/ORIGINAL_REQUEST.md`, L82-L93).
- **Core Architecture & Client Specs**:
  - `architecture.md` (§4, L278-L323): Specifies a Single Adaptive PWA using Vite dynamic imports, splitting delivery into **Mobile Lite ($\le 150\text{ KB}$ gzip)** for 256 kbps networks and **Desktop Studio ($\sim 1.2\text{ MB}$)**, backed by a unified Workbox Service Worker (`sw.js`) and IndexedDB local store (`idb`).
  - `PRD.md` (Features F6 & F14, L150-L154, L186-L188): Specifies parametric memory decay $M(t) = M_0 \cdot \exp(-(\Delta t / (S \cdot D \cdot R))^\alpha)$, warning card at $M(t) < 0.75$, ambient 15-second pop-quiz at $M(t) < 0.50$, and prerequisite locking at $M(t) < 0.30$.
  - `PRD.md` (Feature F7, L155-L158): Specifies asynchronous reverse-teaching against the Lobotomized Turing Novice, evaluated via Proof of Teaching Insight ($\text{PoTI} \ge 0.85$).
  - `TRD.md` (§2.5, L190-L245): Defines the `OfflineSyncEnvelope` schema and 256 kbps bandwidth constraint ($\le 1.2\text{ KB}$ per turn Protobuf/CBOR delta payload).
  - `State.md` (§1, L11-L33): Confirms System Readiness Index is at Phase 1 baseline readiness ($0\%$ software implementation readiness across unbuilt components).

---

## 2. Logic Chain
1. **Separation of Ambient vs Explicit Interaction**:
   - Ambient pop-quizzes occur passively when $M(t) < 0.50 \cdot M_0$ and are brief (15 seconds).
   - In contrast, the new **Explicit Timed-Feynman Mode** gives learners agency to voluntarily initiate a timed conceptual explanation session (60s, 180s, or 300s) on any concept node at any time (e.g., during decay warnings $M(t) < 0.75$, on the retention dashboard, or directly following a Socratic dialogue).
2. **UI Component Placement**:
   - Embedding a dedicated `FeynmanTriggerButton` in the **ConceptCard**, **RetentionDashboard**, and **SessionToolbar** ensures multi-surface access without cluttering the interface.
   - The interactive `TimedFeynmanModal` handles the entire four-phase lifecycle: (A) Pre-flight prompt & duration configuration, (B) Active live countdown timer with hesitation telemetry tracking, (C) Multi-dimensional PoTI score feedback and retention restoration, (D) Local IndexedDB offline queueing.
3. **Telemetry & Bandwidth Compliance**:
   - The frontend API client emits a dedicated `explicit_timed_feynman` telemetry event distinguishing it from ambient decay pop-quizzes.
   - Payloads adhere to the $\le 1.2\text{ KB}$ turn budget, ensuring seamless execution under the 256 kbps envelope and full offline capability via Service Worker + IndexedDB queue.

---

## 3. Caveats
- No existing frontend component files (`.tsx`/`.jsx`) were present in the root workspace yet as the repo is transitioning from Phase 1 specification baseline to code implementation; thus, full component structure, state management, and file creation manifests were designed in accordance with `architecture.md` and `TRD.md`.
- Regional speech-to-text dictation (Indic Whisper) is documented in the design as an optional progressive enhancement; core text input with micro-KaTeX math preview serves as the default universal baseline across all tiers.

---

## 4. Conclusion
The frontend design for the Explicit Timed-Reflection / Timed-Feynman Mode is fully specified, architecturally sound, and compliant with all project constraints:
- **UI Trigger Entry Points**: Concept Card, Retention Decay Dashboard, Socratic Session Toolbar.
- **Interactive Component**: `TimedFeynmanModal.tsx` with `FeynmanCountdownTimer.tsx`, `FeynmanExplanationInput.tsx`, and `FeynmanFeedbackCard.tsx`.
- **State & Store**: `src/store/feynmanStore.ts` managing active timers, draft explanations, and optimistic offline updates.
- **API Integration**: REST/Protobuf endpoints `/api/v1/reflection/feynman/start` and `/submit` emitting distinct `explicit_timed_feynman` telemetry metrics and queueing offline in IndexedDB under 256 kbps constraints.

---

## 5. Verification Method
1. Inspect `analysis.md` in `.agents/teamwork_preview_explorer_feynman_frontend/analysis.md` for complete TypeScript schemas, component designs, and UI wireframes.
2. Review file change register in `analysis.md` (§6) detailing 8 new files to create and 5 existing files/services to modify upon implementation kickoff.
3. Verify compliance of proposed payload sizes ($\le 1.2\text{ KB}$) and Mobile Lite shell ($\le 150\text{ KB}$) against `TRD.md` §2.5.
