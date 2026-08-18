# Next.js Frontend & Project Governance Comprehensive Review Report

**Review Date**: 2026-08-18  
**Reviewer Role**: reviewer_frontend_code (Quality Reviewer & Adversarial Critic)  
**Target Subsystem**: `frontend/` (Next.js 14 App Router) & Workspace Root Governance Docs  
**Verdict**: **REQUEST_CHANGES (REVISE)**

---

## Executive Summary

A comprehensive quality, architectural, and adversarial code review was executed on the Next.js 14 frontend application in `frontend/` and the workspace root governance synchronization files (`PRD.md`, `TRD.md`, `architecture.md`, `ToDo.md`, `Roadmap.md`, `State.md`, `context.md`).

While the UI/UX architecture, component hierarchy, 4-theme CSS custom properties design system, Framer Motion spring physics, and domain-rich mock datasets are exceptionally well-structured and aligned with the project specification (Feature 11, Section 2.6, Section 4.1), **the build currently fails with compilation errors (`npx tsc --noEmit`) and linter failures (`npm run lint` / `npm run build`)**. 

Because `npm run build` fails, the work cannot be approved in its current state. Specific line-level defects must be revised.

---

## 1. Findings Matrix

| Finding ID | Severity | Category | File Location | Description |
|---|---|---|---|---|
| **F-01** | **CRITICAL** | Type Safety / Build | `frontend/src/app/employer/page.tsx:22` | JSX LaTeX `{E}` expression parsing error (`Cannot find name 'E'`) |
| **F-02** | **CRITICAL** | Type Safety / Build | `frontend/src/app/graph/page.tsx:92` | JSX LaTeX `{d}` expression parsing error (`Cannot find name 'd'`) |
| **F-03** | **CRITICAL** | Type Safety / Build | `frontend/src/components/DecayPopQuizDrawer.tsx:344` | JSX LaTeX `{d}` expression parsing error (`Cannot find name 'd'`) |
| **F-04** | **CRITICAL** | Module Exports / Build | `frontend/src/components/layout/Navbar.tsx:1` | Attempting to export non-existent `default` export from `../Navbar` |
| **F-05** | **CRITICAL** | Module Exports / Build | `frontend/src/components/layout/ThemeSwitcher.tsx:1` | Attempting to export non-existent `default` export from `../ThemeSwitcher` |
| **F-06** | **MAJOR** | ESLint / Build Blocker | `frontend/src/components/CandidateDossierModal.tsx:321, 330` | Unescaped double quotes `"` violating `react/no-unescaped-entities` |
| **F-07** | **MAJOR** | React Hooks / Linter | `frontend/src/components/DecayPopQuizDrawer.tsx:72`, `FeynmanModeModal.tsx:76` | `useEffect` missing callback dependencies (`handleTimeout`, `handleComplete`) |
| **F-08** | **MEDIUM** | Architectural Redundancy | `frontend/src/components/shared/DecayPopQuizDrawer.tsx` vs `frontend/src/components/DecayPopQuizDrawer.tsx` | Redundant duplicate drawer implementations with divergent type imports |
| **F-09** | **MEDIUM** | Type Alignment | `frontend/src/types/index.ts` vs `frontend/src/types/graph.ts` | Discrepancy in Evidence Vector property naming (`v5_failure` / `v7_time` vs `v5_struggle` / `v7_temporal_retention`) |
| **F-10** | **MINOR** | Resource Cleanup | `frontend/src/components/SocraticChat.tsx:74-146` | Cascading `setTimeout` and `setInterval` streaming timers lack unmount abort handling |

---

## 2. Detailed Quality & Correctness Review

### 2.1 TypeScript Safety & Compilation (`tsc --noEmit`)

Running `npx tsc --noEmit` yields 6 fatal compilation errors:

1. **`src/app/employer/page.tsx:22`**:
   ```tsx
   // Existing:
   <p className="text-xs text-foreground-secondary mt-1">
     Query candidates by verified multi-vector capabilities ($\mathbf{E} = (v_1 \dots v_7)$) rather than keyword resumes.
   </p>
   ```
   *Defect*: The curly braces in `\mathbf{E}` are parsed by JSX as a JavaScript interpolation `{E}`.
   *Correction*: Escape braces or wrap in string literal: `{$\mathbf{E} = (v_1 \dots v_7)$}` or `(\$\mathbf\{E\} = (v_1 \dots v_7)\$)`.

2. **`src/app/graph/page.tsx:92`**:
   ```tsx
   // Existing:
   <p className="text-xs text-foreground-secondary">
     Ebbinghaus memory decay triggers passive micro-quizzes restoring half-life ($S = 2.4\text{d} \rightarrow 7.8\text{d}$, $\Delta S = +0.35$).
   </p>
   ```
   *Defect*: `\text{d}` is parsed as `{d}` (variable `d` lookup).
   *Correction*: Escape as `2.4\text{'{d}'}` or write as text: `($S = 2.4\text{d} \rightarrow 7.8\text{d}$)`.

3. **`src/components/DecayPopQuizDrawer.tsx:344`**:
   ```tsx
   // Existing:
   <span className="text-success flex items-center gap-1">
     <span className="w-2 h-0.5 bg-success inline-block" /> Restored ($S = 7.8\text{d}$)
   </span>
   ```
   *Defect*: Same JSX brace evaluation on `\text{d}`.
   *Correction*: Escape braces `7.8\text{'{d}'}`.

4. **`src/components/layout/Navbar.tsx:1` & `src/components/layout/ThemeSwitcher.tsx:1`**:
   ```tsx
   // Existing in layout/Navbar.tsx:
   export { Navbar, default } from '../Navbar';
   // Existing in layout/ThemeSwitcher.tsx:
   export { ThemeSwitcher, default } from '../ThemeSwitcher';
   ```
   *Defect*: `src/components/Navbar.tsx` only exports `export const Navbar: React.FC`, and `src/components/ThemeSwitcher.tsx` only exports `export const ThemeSwitcher: React.FC`. Neither has `export default`.
   *Correction*: Either add `export default Navbar;` / `export default ThemeSwitcher;` in the source files, or in the alias files write:
   ```tsx
   export { Navbar } from '../Navbar';
   export { Navbar as default } from '../Navbar';
   ```

---

### 2.2 Next.js Build & ESLint Verification (`npm run build` / `npm run lint`)

Running `npm run lint` and `npm run build` fails with:

1. **`src/components/CandidateDossierModal.tsx:321, 330`**:
   ```tsx
   // Line 321:
   <p className="text-foreground-secondary italic">
     "{candidate.blinded_transcript.tutor_probe}"
   </p>
   // Line 330:
   <p className="text-foreground bg-card/60 p-3 rounded-lg border border-border/60 leading-relaxed">
     "{candidate.blinded_transcript.candidate_response}"
   </p>
   ```
   *Defect*: Direct unescaped `"` characters in JSX text trigger ESLint `react/no-unescaped-entities` errors, aborting the Next.js production build.
   *Correction*: Use `&ldquo;{candidate.blinded_transcript.tutor_probe}&rdquo;` or `{`"${candidate.blinded_transcript.tutor_probe}"`}`.

2. **`useEffect` Exhaustive Dependencies**:
   - `src/components/DecayPopQuizDrawer.tsx:72`: Wrap `handleTimeout` with `useCallback` or pass dependencies correctly.
   - `src/components/FeynmanModeModal.tsx:76`: Wrap `handleComplete` with `useCallback` or pass dependencies correctly.

---

### 2.3 Adversarial Stress-Testing & Edge Cases

1. **Dual Schema Naming Divergence**:
   - In `src/types/index.ts`, `EvidenceVectors` defines `v5_failure: number;` and `v7_time: number;`.
   - In `src/types/graph.ts` and `src/types/employer.ts`, `SevenEvidenceVectors` defines `v5_struggle: number;` and `v7_temporal_retention: number;`.
   - *Impact*: Components expecting `v5_struggle` fail when fed `mockData.ts` objects that have `v5_failure`. Reconciling these into a unified canonical type or mapping alias in `src/types/index.ts` is required.

2. **Component Duplication**:
   - `src/components/DecayPopQuizDrawer.tsx` (377 lines, imports `../types/decay`, uses `generateReboundCurveData`) vs `src/components/shared/DecayPopQuizDrawer.tsx` (278 lines, imports `@/types`).
   - `PopQuizContext.tsx` imports `../components/DecayPopQuizDrawer.tsx`.
   - *Recommendation*: Standardize on one implementation and remove orphan duplicates.

3. **Unmount Mid-Stream in SocraticChat**:
   - In `src/components/SocraticChat.tsx`, simulated streaming uses `setInterval` without saving `streamInterval` in a `useRef` that is cleared if the user navigates away mid-stream.
   - *Recommendation*: Store interval/timeout refs and clear on component unmount.

---

## 3. Governance Document Synchronization Verification

The 6 workspace root governance documents were reviewed for fidelity to the frontend implementation:

| Document | Verified Section | Status | Comments |
|---|---|---|---|
| `PRD.md` | Feature 11 (F11.1–F11.7) | **PASS** | Complete specifications for App Router, 3 core flows, 4 theme palettes, Framer Motion springs, PopQuizContext, and low-bandwidth PWA. |
| `TRD.md` | Section 2.6 | **PASS** | Detailed specs for framework, custom properties token matrix, spring config, waveform math formula, and build criteria. |
| `architecture.md` | Section 4 (4.1–4.4) | **PASS** | Route map (`/`, `/learner`, `/graph`, `/employer`), component hierarchy tree, and client state architecture fully updated. |
| `ToDo.md` | Sprint 1 Tasks 1.0b & 1.0c | **ACTION NEEDED** | Tasks are marked `[x]`, but line 56 claiming `verify next build passes with 0 errors` is currently invalid until build errors are fixed. |
| `Roadmap.md` | Phase 1 Sprint 1 (D1.0b) | **ACTION NEEDED** | Item 5 claiming `Frontend Application Build & Theme Verification Test [PASS]` is currently invalid until build errors are fixed. |
| `State.md` | SRI Table & Codebase State | **PASS** | Status accurately references TASK-002/TASK-002b frontend completion. |
| `context.md` | Section 4.1 Component Map | **PASS** | Component map mirrors directory tree and theme specifications. |

---

## 4. Remediation Checklist for Implementer

To achieve full approval, the implementer must execute the following surgical fixes:

1. **Fix JSX Unescaped LaTeX Braces**:
   - In `frontend/src/app/employer/page.tsx:22`: Replace `\mathbf{E}` with `\mathbf{'{E}'}` or plain text.
   - In `frontend/src/app/graph/page.tsx:92`: Replace `\text{d}` with `\text{'{d}'}` or plain text.
   - In `frontend/src/components/DecayPopQuizDrawer.tsx:344`: Replace `\text{d}` with `\text{'{d}'}`.
2. **Fix Re-export Aliases**:
   - In `frontend/src/components/layout/Navbar.tsx`: Change to `export { Navbar } from '../Navbar'; export { Navbar as default } from '../Navbar';`
   - In `frontend/src/components/layout/ThemeSwitcher.tsx`: Change to `export { ThemeSwitcher } from '../ThemeSwitcher'; export { ThemeSwitcher as default } from '../ThemeSwitcher';`
   - In `frontend/src/components/Navbar.tsx` & `ThemeSwitcher.tsx`: Add `export default Navbar;` and `export default ThemeSwitcher;`.
3. **Fix ESLint Unescaped Entities**:
   - In `frontend/src/components/CandidateDossierModal.tsx:321, 330`: Replace unescaped quotes with `&ldquo;...&rdquo;` or `&quot;...&quot;`.
4. **Fix React Hook Dependencies**:
   - In `frontend/src/components/DecayPopQuizDrawer.tsx` and `frontend/src/components/FeynmanModeModal.tsx`: Wrap timer callback handlers in `useCallback` or address exhaustive deps.
5. **Verify Build**:
   - Run `npx tsc --noEmit` -> Must exit with code 0 (0 errors).
   - Run `npm run lint` -> Must exit with code 0 (0 errors).
   - Run `npm run build` -> Must succeed with static and edge routes compiled cleanly.
