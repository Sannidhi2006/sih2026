# Adversarial Challenge Report: Frontend Build, Lint & Import Integrity

**Verdict**: ❌ **FAIL** (6 Compile/Type Errors, 4 Lint Errors, 2 Lint Warnings, 1 Build Pipeline Failure)  
**Target**: `c:\Users\Vinyas G M\OneDrive\Desktop\SIH\frontend`  
**Execution Date**: 2026-08-18  
**Agent**: Challenger (`challenger_frontend_build`)

---

## Executive Summary

An empirical verification and adversarial stress-test of the Next.js frontend application was conducted across the dependency graph, TypeScript compilation (`tsc --noEmit`), ESLint conformance (`next lint`), and the Next.js production build pipeline (`next build`).

While the npm dependency tree in `package.json` resolves cleanly after `npm install` (410 packages audited, 0 unmet dependencies), **the Next.js production build (`npm run build`) and ESLint (`npm run lint`) FAIL** due to multiple unescaped JSX brace interpolations in LaTeX formulas, broken re-export contracts for default module exports, unescaped entity lint violations, and missing hook dependencies.

---

## Empirical Verification Results Matrix

| Check | Command Executed | Result | Defects Found |
|---|---|---|---|
| **1. Package Resolution** | `npm ls --depth=0` | **PASS** | 0 unmet dependencies, all peer/dev dependencies resolved cleanly |
| **2. TypeScript Type Check** | `node node_modules/typescript/lib/tsc.js --noEmit` | ❌ **FAIL** | 6 compilation errors (TS2304, TS2305) |
| **3. ESLint Health** | `npm run lint` | ❌ **FAIL** | 4 errors (`react/no-unescaped-entities`), 2 warnings (`react-hooks/exhaustive-deps`) |
| **4. Next.js Build** | `npm run build` | ❌ **FAIL** | Build fails during typecheck/lint validation (Exit Code 1); no static page routes generated |

---

## Detailed Defects & Failure Modes

### 1. [CRITICAL] TS2304 — JSX Curly Brace Variable Interpolation in LaTeX Text
In JSX, curly braces `{...}` denote embedded JavaScript expressions. Writing LaTeX syntax like `\mathbf{E}` or `\text{d}` directly inside JSX string nodes causes the JSX parser to treat `{E}` and `{d}` as JavaScript identifiers, throwing `TS2304: Cannot find name 'E'` / `TS2304: Cannot find name 'd'`.

#### Locations:
1. **`src/app/employer/page.tsx:22:78`**
   ```tsx
   // Line 22
   <p className="text-xs text-foreground-secondary mt-1">
     Query candidates by verified multi-vector capabilities ($\mathbf{E} = (v_1 \dots v_7)$) rather than keyword resumes. Cryptographically sealed with Stwo M31 STARKs.
   </p>
   ```
   - **Log**: `src/app/employer/page.tsx(22,78): error TS2304: Cannot find name 'E'.`

2. **`src/app/graph/page.tsx:92:103` & `92:127`**
   ```tsx
   // Line 92
   <p className="text-xs text-foreground-secondary">
     Ebbinghaus memory decay triggers passive micro-quizzes restoring half-life ($S = 2.4\text{d} \rightarrow 7.8\text{d}$, $\Delta S = +0.35$).
   </p>
   ```
   - **Log**: `src/app/graph/page.tsx(92,103): error TS2304: Cannot find name 'd'.`

3. **`src/components/DecayPopQuizDrawer.tsx:344:106`**
   ```tsx
   // Line 344
   <span className="text-success flex items-center gap-1">
     <span className="w-2 h-0.5 bg-success inline-block" /> Restored ($S = 7.8\text{d}$)
   </span>
   ```
   - **Log**: `src/components/DecayPopQuizDrawer.tsx(344,106): error TS2304: Cannot find name 'd'.`

---

### 2. [CRITICAL] TS2305 — Broken Re-export Contracts for Default Exports
The bridge files in `src/components/layout/` attempt to re-export `default` from underlying component files that only define named exports.

#### Locations:
1. **`src/components/layout/Navbar.tsx:1:18`**
   ```tsx
   // Line 1
   export { Navbar, default } from '../Navbar';
   ```
   - **Underlying File (`src/components/Navbar.tsx`)**: exports `export const Navbar: React.FC = () => { ... }` without an `export default Navbar;`.
   - **Log**: `src/components/layout/Navbar.tsx(1,18): error TS2305: Module '"../Navbar"' has no exported member 'default'.`

2. **`src/components/layout/ThemeSwitcher.tsx:1:25`**
   ```tsx
   // Line 1
   export { ThemeSwitcher, default } from '../ThemeSwitcher';
   ```
   - **Underlying File (`src/components/ThemeSwitcher.tsx`)**: exports `export const ThemeSwitcher: React.FC = () => { ... }` without an `export default ThemeSwitcher;`.
   - **Log**: `src/components/layout/ThemeSwitcher.tsx(1,25): error TS2305: Module '"../ThemeSwitcher"' has no exported member 'default'.`

---

### 3. [HIGH] ESLint Errors — `react/no-unescaped-entities`
Unescaped double-quote characters `"` in JSX text nodes trigger ESLint hard errors during `next lint` and `next build`.

#### Locations:
**`src/components/CandidateDossierModal.tsx`**:
```tsx
// Lines 320-322
<p className="text-foreground-secondary italic">
  "{candidate.blinded_transcript.tutor_probe}"
</p>

// Lines 329-331
<p className="text-foreground bg-card/60 p-3 rounded-lg border border-border/60 leading-relaxed">
  "{candidate.blinded_transcript.candidate_response}"
</p>
```
- **Log**:
  - `321:23 Error: '"' can be escaped with '&quot;', '&ldquo;', '&#34;', '&rdquo;'. react/no-unescaped-entities`
  - `321:66 Error: '"' can be escaped with '&quot;', '&ldquo;', '&#34;', '&rdquo;'. react/no-unescaped-entities`
  - `330:23 Error: '"' can be escaped with '&quot;', '&ldquo;', '&#34;', '&rdquo;'. react/no-unescaped-entities`
  - `330:73 Error: '"' can be escaped with '&quot;', '&ldquo;', '&#34;', '&rdquo;'. react/no-unescaped-entities`

---

### 4. [MEDIUM] ESLint Warnings — `react-hooks/exhaustive-deps`
Missing dependencies in `useEffect` callbacks can lead to stale closures during active timers and evaluations.

#### Locations:
1. **`src/components/DecayPopQuizDrawer.tsx:72:6`**
   - **Log**: `Warning: React Hook useEffect has a missing dependency: 'handleTimeout'. Either include it or remove the dependency array. react-hooks/exhaustive-deps`
2. **`src/components/FeynmanModeModal.tsx:76:6`**
   - **Log**: `Warning: React Hook useEffect has a missing dependency: 'handleComplete'. Either include it or remove the dependency array. react-hooks/exhaustive-deps`

---

## Actionable Remediation Blueprint

To achieve 100% clean build, 0 errors, and 0 warnings:

1. **Fix JSX LaTeX Braces**:
   - `src/app/employer/page.tsx`:
     Change: `($\mathbf{E} = (v_1 \dots v_7)$)`  
     To: `{"($\\mathbf{E} = (v_1 \\dots v_7)$)"}` or `(&#36;\mathbf&#123;E&#125; = (v_1 \dots v_7)&#36;)`
   - `src/app/graph/page.tsx`:
     Change: `($S = 2.4\text{d} \rightarrow 7.8\text{d}$, $\Delta S = +0.35$)`  
     To: `{"($S = 2.4\\text{d} \\rightarrow 7.8\\text{d}, \\Delta S = +0.35$)"}`
   - `src/components/DecayPopQuizDrawer.tsx`:
     Change: `Restored ($S = 7.8\text{d}$)`  
     To: `Restored {"($S = 7.8\\text{d}$)"}`

2. **Fix Default Re-exports**:
   - In `src/components/Navbar.tsx`, add `export default Navbar;` at the bottom of the file (or change `src/components/layout/Navbar.tsx` to `export { Navbar } from '../Navbar'; export default Navbar;`).
   - In `src/components/ThemeSwitcher.tsx`, add `export default ThemeSwitcher;` at the bottom of the file (or change `src/components/layout/ThemeSwitcher.tsx` to `export { ThemeSwitcher } from '../ThemeSwitcher'; export default ThemeSwitcher;`).

3. **Escape Double Quotes in JSX**:
   - In `src/components/CandidateDossierModal.tsx`:
     - Line 321: `&quot;{candidate.blinded_transcript.tutor_probe}&quot;`
     - Line 330: `&quot;{candidate.blinded_transcript.candidate_response}&quot;`

4. **Address Hook Dependencies**:
   - Wrap `handleTimeout` in `useCallback` in `DecayPopQuizDrawer.tsx` or use `useRef` for timeout callback.
   - Wrap `handleComplete` in `useCallback` in `FeynmanModeModal.tsx` or use `useRef` for complete callback.
