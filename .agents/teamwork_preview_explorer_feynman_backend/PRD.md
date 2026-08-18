# Product Requirements Document (PRD): Explicit Timed-Reflection / Timed-Feynman Mode Extension

## 1. Objective & Problem Statement
Extend the Self-Sovereign Socratic Engine's memory retention system by adding an explicit, voluntary, timed-reflection / timed-Feynman mode. While ambient decay pop-quizzes occur automatically at critical thresholds ($M(t) < 0.50$), this feature empowers learners to proactively test, consolidate, and accelerate conceptual retention through structured reverse-teaching within selectable time envelopes (60s, 180s, 300s).

## 2. User Stories
- **US-1**: As a learner, I want to proactively initiate a timed Feynman reflection from a concept card or dashboard so I can reinforce concepts before they decay.
- **US-2**: As a learner, I want to choose a target duration (1m, 3m, 5m) and prompt type (ELI10, Analogy, Derivation) that matches my current study goals.
- **US-3**: As a learner, I want instant multi-dimensional feedback on my explanation (Clarity, Simplicity, Analogy, Resolution) and a corresponding boost to my memory stability half-life.
- **US-4**: As an educational researcher / system operator, I want all explicit reflection events logged with distinct telemetry metrics to distinguish voluntary deep synthesis from ambient pop-quiz recall.

## 3. Functional Requirements
- **FR-1 Explicit Triggering**: Provide voluntary entrypoints on ConceptCard, RetentionDashboard, and SessionToolbar.
- **FR-2 Time Envelopes**: Support 60s, 180s, and 300s durations with a single optional 30s extension.
- **FR-3 PoTI Rubric Evaluation**: Evaluate learner explanations across Diagnostic Clarity (30%), Conceptual Simplicity (25%), Analogy Accuracy (25%), and Resolution (20%).
- **FR-4 Dynamic Stability Gain**: Augment memory stability $S$ according to $\Delta S = \beta \cdot \text{PoTI} \cdot \sqrt{T_{\text{actual}} / 60}$, resetting $t_{\text{last\_verified}}$.
- **FR-5 Telemetry Separation**: Emit `timed_feynman_reflection_event` with `source: "explicit_timed_feynman"` to Redpanda topic `telemetry.reflection.feynman.v1`.
