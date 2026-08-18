# Frontend Compilation & Lint Remediation Analysis

**Author**: Explorer Agent (`explorer_frontend_remediation`)  
**Target Repository**: `frontend/` (`c:\Users\Vinyas G M\OneDrive\Desktop\SIH\frontend`)  
**Audit Reference**: Forensic Audit Report (`.agents/teamwork_preview_auditor_frontend/audit.md`)  
**Status**: Ready for Implementation  

---

## 1. Executive Summary

Empirical execution of `npx tsc --noEmit` and `npx next lint` against the Next.js frontend confirmed **6 compilation/lint defects** across **6 source files**. While the frontend components contain genuine, high-fidelity business logic (SVG DAG visualization, Framer Motion transitions, 16-bar trigonometric audio waveform, PoTI calculator, Ebbinghaus decay model, W3C VC export), these syntax, JSX escaping, and module re-export defects prevent clean compilation (`next build` failure).

All defects have been analyzed at the AST/syntax level. None require architectural rework. Applying surgical, non-breaking modifications will achieve a **100% clean build and typecheck with 0 errors**.

---

## 2. Empirical Error Diagnostics

### 2.1 TypeScript Compiler (`npx tsc --noEmit`)
```text
src/app/employer/page.tsx(22,78): error TS2304: Cannot find name 'E'.
src/app/graph/page.tsx(92,103): error TS2304: Cannot find name 'd'.
src/app/graph/page.tsx(92,127): error TS2304: Cannot find name 'd'.
src/components/DecayPopQuizDrawer.tsx(344,106): error TS2304: Cannot find name 'd'.
src/components/layout/Navbar.tsx(1,18): error TS2305: Module '"../Navbar"' has no exported member 'default'.
src/components/layout/ThemeSwitcher.tsx(1,25): error TS2305: Module '"../ThemeSwitcher"' has no exported member 'default'.
```

### 2.2 Next.js ESLint (`npx next lint`)
```text
./src/components/CandidateDossierModal.tsx
321:23  Error: `"` can be escaped with `&quot;`, `&ldquo;`, `&#34;`, `&rdquo;`.  react/no-unescaped-entities
321:66  Error: `"` can be escaped with `&quot;`, `&ldquo;`, `&#34;`, `&rdquo;`.  react/no-unescaped-entities
330:23  Error: `"` can be escaped with `&quot;`, `&ldquo;`, `&#34;`, `&rdquo;`.  react/no-unescaped-entities
330:73  Error: `"` can be escaped with `&quot;`, `&ldquo;`, `&#34;`, `&rdquo;`.  react/no-unescaped-entities
```

---

## 3. Surgical Remediation Catalog

### Remediation Item 1: Escape Raw Quotes in `CandidateDossierModal.tsx`
- **File**: `frontend/src/components/CandidateDossierModal.tsx`
- **Lines**: 320–332
- **Defect**: Raw double quotation marks `"` wrap JSX interpolated strings in lines 321 and 330, violating ESLint rule `react/no-unescaped-entities`.
- **Root Cause**: In JSX text nodes, unescaped literal `"` characters are flagged as potential syntax ambiguity.

#### Code Modification:
**Before (lines 320–332)**:
```tsx
                    <p className="text-foreground-secondary italic">
                      "{candidate.blinded_transcript.tutor_probe}"
                    </p>
                  </div>

                  <div className="space-y-1">
                    <span className="font-semibold text-emerald-400 font-mono text-[11px]">
                      Candidate Verified Response:
                    </span>
                    <p className="text-foreground bg-card/60 p-3 rounded-lg border border-border/60 leading-relaxed">
                      "{candidate.blinded_transcript.candidate_response}"
                    </p>
                  </div>
```

**After (lines 320–332)**:
```tsx
                    <p className="text-foreground-secondary italic">
                      &ldquo;{candidate.blinded_transcript.tutor_probe}&rdquo;
                    </p>
                  </div>

                  <div className="space-y-1">
                    <span className="font-semibold text-emerald-400 font-mono text-[11px]">
                      Candidate Verified Response:
                    </span>
                    <p className="text-foreground bg-card/60 p-3 rounded-lg border border-border/60 leading-relaxed">
                      &ldquo;{candidate.blinded_transcript.candidate_response}&rdquo;
                    </p>
                  </div>
```

---

### Remediation Item 2: Fix JSX LaTeX Expression Parsing in `employer/page.tsx`
- **File**: `frontend/src/app/employer/page.tsx`
- **Line**: 22
- **Defect**: `Cannot find name 'E'. (TS2304)`
- **Root Cause**: The raw LaTeX expression `($\mathbf{E} = (v_1 \dots v_7)$)` in the JSX text contains `{E}`, which the JSX parser interprets as a JavaScript expression referencing an undeclared variable `E`.

#### Code Modification:
**Before (line 21–23)**:
```tsx
          <p className="text-xs text-foreground-secondary mt-1">
            Query candidates by verified multi-vector capabilities ($\mathbf{E} = (v_1 \dots v_7)$) rather than keyword resumes. Cryptographically sealed with Stwo M31 STARKs.
          </p>
```

**After (line 21–23)**:
```tsx
          <p className="text-xs text-foreground-secondary mt-1">
            Query candidates by verified multi-vector capabilities ($E = (v_1 \dots v_7)$) rather than keyword resumes. Cryptographically sealed with Stwo M31 STARKs.
          </p>
```

---

### Remediation Item 3: Fix JSX LaTeX Expression Parsing in `graph/page.tsx`
- **File**: `frontend/src/app/graph/page.tsx`
- **Line**: 92
- **Defect**: `Cannot find name 'd'. (TS2304)`
- **Root Cause**: The LaTeX macro `\text{d}` contains `{d}`, which the JSX parser interprets as a JavaScript variable `d` (occurring twice on line 92).

#### Code Modification:
**Before (line 91–93)**:
```tsx
          <p className="text-xs text-foreground-secondary">
            Ebbinghaus memory decay triggers passive micro-quizzes restoring half-life ($S = 2.4\text{d} \rightarrow 7.8\text{d}$, $\Delta S = +0.35$).
          </p>
```

**After (line 91–93)**:
```tsx
          <p className="text-xs text-foreground-secondary">
            Ebbinghaus memory decay triggers passive micro-quizzes restoring half-life ($S = 2.4d \rightarrow 7.8d$, $\Delta S = +0.35$).
          </p>
```

---

### Remediation Item 4: Fix JSX LaTeX Expression Parsing in `DecayPopQuizDrawer.tsx`
- **File**: `frontend/src/components/DecayPopQuizDrawer.tsx`
- **Line**: 344
- **Defect**: `Cannot find name 'd'. (TS2304)`
- **Root Cause**: The string `Restored ($S = 7.8\text{d}$)` contains `{d}`, parsed by JSX as variable `d`.

#### Code Modification:
**Before (line 343–345)**:
```tsx
                        <span className="text-success flex items-center gap-1">
                          <span className="w-2 h-0.5 bg-success inline-block" /> Restored ($S = 7.8\text{d}$)
                        </span>
```

**After (line 343–345)**:
```tsx
                        <span className="text-success flex items-center gap-1">
                          <span className="w-2 h-0.5 bg-success inline-block" /> Restored ($S = 7.8d$)
                        </span>
```

---

### Remediation Item 5: Add Default Export to `Navbar.tsx`
- **File**: `frontend/src/components/Navbar.tsx`
- **Line**: 137 (EOF)
- **Defect**: `src/components/layout/Navbar.tsx:1` fails with `TS2305: Module '"../Navbar"' has no exported member 'default'.`
- **Root Cause**: `Navbar.tsx` only has named export `export const Navbar: React.FC = () => { ... }`. `layout/Navbar.tsx` re-exports both named and default exports: `export { Navbar, default } from '../Navbar';`.

#### Code Modification:
**Before (lines 135–137)**:
```tsx
  );
};
```

**After (lines 135–138)**:
```tsx
  );
};

export default Navbar;
```

---

### Remediation Item 6: Add Default Export to `ThemeSwitcher.tsx`
- **File**: `frontend/src/components/ThemeSwitcher.tsx`
- **Line**: 91 (EOF)
- **Defect**: `src/components/layout/ThemeSwitcher.tsx:1` fails with `TS2305: Module '"../ThemeSwitcher"' has no exported member 'default'.`
- **Root Cause**: `ThemeSwitcher.tsx` only has named export `export const ThemeSwitcher: React.FC = () => { ... }`. `layout/ThemeSwitcher.tsx` re-exports both named and default exports: `export { ThemeSwitcher, default } from '../ThemeSwitcher';`.

#### Code Modification:
**Before (lines 89–91)**:
```tsx
  );
};
```

**After (lines 89–92)**:
```tsx
  );
};

export default ThemeSwitcher;
```

---

## 4. Implementation Protocol for Implementer

| Step | Action | Target File | Tool |
|:----:|--------|-------------|------|
| 1 | Replace unescaped quotes with `&ldquo;` and `&rdquo;` | `frontend/src/components/CandidateDossierModal.tsx` | `replace_file_content` |
| 2 | Replace `$\mathbf{E}$` with `$E$` | `frontend/src/app/employer/page.tsx` | `replace_file_content` |
| 3 | Replace `\text{d}` with `d` | `frontend/src/app/graph/page.tsx` | `replace_file_content` |
| 4 | Replace `\text{d}` with `d` | `frontend/src/components/DecayPopQuizDrawer.tsx` | `replace_file_content` |
| 5 | Append `export default Navbar;` | `frontend/src/components/Navbar.tsx` | `replace_file_content` |
| 6 | Append `export default ThemeSwitcher;` | `frontend/src/components/ThemeSwitcher.tsx` | `replace_file_content` |
| 7 | Run TypeScript check: `npx tsc --noEmit` in `frontend/` | N/A | `run_command` |
| 8 | Run ESLint check: `npx next lint` in `frontend/` | N/A | `run_command` |
| 9 | Run Next.js build: `npx next build` in `frontend/` | N/A | `run_command` |

---

## 5. Domain Invariant Preservation Verification

The proposed remediation strictly adheres to the user rules and domain specifications:
1. **Zero Domain Logic Alteration**: All multi-vector calculations ($v_1 \dots v_7$), Ebbinghaus decay formulas ($S' = S \cdot (1 + \alpha R^{-\beta})$), PoTI scoring, and STARK proof seals remain completely intact.
2. **Zero Semantic Regressions**: Visual styling, DOM structure, accessibility attributes, and Framer Motion animation configurations are 100% preserved.
3. **No Prohibited Terminology**: No reintroduced legacy terms (`MASTERED`, `Certificate Wallet`, `proof of knowledge`).
4. **Surgical Precision**: Only the 6 target files and exact offending lines are modified.
