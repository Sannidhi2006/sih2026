# Efficacy Study Protocol v2.0

> **Methodological Framework**: Adapted from SRI International's Evaluation Protocol for AI Tutors (Khanmigo Study Model).

---

## 1. Study Overview & Research Questions

This document outlines the protocol for a **Small-N (N = 40 learners)** randomized controlled trial (RCT) / quasi-experimental study designed to evaluate the pedagogical efficacy, learning velocity, metacognitive calibration, and multidimensional evidence vector progression of the Socratic AI Tutoring Platform.

### 1.1 Core Research Questions (RQs)

- **RQ1 (Learning Gains & Capability Demonstration)**: Does Socratic AI tutoring lead to statistically significant higher demonstrated competence compared to standard self-study / static practice in target math domains?
- **RQ2 (Learning Efficiency)**: How does time-on-task per concept with Demonstrated Competence compare between treatment and control groups?
- **RQ3 (Metacognitive Calibration)**: Does interaction with the Socratic tutor reduce overconfidence (illusion of competence) measured via pre/post calibration error?
- **RQ4 (Multi-Vector Evidence Growth & Persistence)**: Does Socratic interaction produce balanced growth across the 7 Evidence Vectors (questioning $v_1$, application $v_2$, transfer $v_3$, explanation $v_4$, failure struggle $v_5$, recovery $v_6$, and temporal retention $v_7$)?

---

## 2. Experimental Study Design

### 2.1 Sample Size & Cohort Allocation

```
                   Target Cohort: N = 40 Students (Grade 9-10 Math)
                                         │
                 ┌───────────────────────┴───────────────────────┐
                 ▼                                               ▼
     Control Group (n = 20)                          Treatment Group (n = 20)
 (Standard Practice + Static Solutions)           (Socratic AI Tutor Platform)
```

- **Total Sample ($N$)**: 40 students (Grade 9 Algebra & Linear Equations).
- **Control Group ($n_C = 20$)**: Students receive traditional digital problem sets with static step-by-step text answer keys upon submission.
- **Treatment Group ($n_T = 20$)**: Students interact with the Socratic AI Tutor providing dynamic adaptive hints, POMDP difficulty adjustments, verified CAS math checking, and Timed Feynman reflection.
- **Study Duration**: 4 weeks (16 total study hours per student).

---

### 2.2 Study Sequence Timeline

```
Week 1: Onboarding, IRB/Parental Consent (DPDP v2.0 Flow), Baseline Pre-Assessment
  │
Week 2-3: Active Learning Phase (4 Sessions/Week, 45 Min/Session)
  │       • Control: Static Practice
  │       • Treatment: Socratic AI Tutor (Accumulating v1..v6 Evidence)
  │
Week 4: Post-Assessment, Delayed Retention Test (1 Week Later for v7), Exit Surveys
```

---

## 3. Domain Selection & Assessment Instruments

### 3.1 Domain Selection

The study targets **Algebra & Linear Equations (Grade 9 Standards)**:
1. Multi-step linear equations ($ax + b = cx + d$).
2. Quadratic factorization & quadratic formula applications.
3. Systems of linear equations in 2 variables.

### 3.2 Assessment Instrumentation

1. **Pre-Assessment ($A_{\text{pre}}$)**: 25-item validated test measuring baseline conceptual and procedural competence (Rasch model calibrated, difficulty $\beta \in [-2.0, +2.0]$).
2. **Post-Assessment ($A_{\text{post}}$)**: 25-item parallel form test assessing immediate post-intervention demonstrated competence across application ($v_2$), transfer ($v_3$), and explanation ($v_4$) vectors.
3. **Delayed Retention Assessment ($A_{\text{retention}}$)**: 15-item test administered 14 days post-intervention to evaluate Evidence Vector $v_7$ (temporal stability & retention decay resistance).
4. **Metacognition & Confidence Probes**: Item-level 4-point confidence ratings attached to every assessment item:
   - 1 = Guessing | 2 = Somewhat Unsure | 3 = Confident | 4 = Absolutely Certain.

---

## 4. Primary & Secondary Outcome Measures

| Measure Type | Variable Name | Operational Definition & Formula |
| :--- | :--- | :--- |
| **Primary** | Normalized Gain Score ($g$) | $g = \frac{\text{Post}\% - \text{Pre}\%}{100\% - \text{Pre}\%}$ |
| **Primary** | Hedges' $g$ Effect Size | $g^* = J \times \frac{\bar{X}_T - \bar{X}_C}{s_{\text{pooled}}}$ |
| **Secondary**| Learning Velocity ($V_L$) | $V_L = \frac{\text{Capabilities with Demonstrated Competence}}{\text{Total Time on Task (Hours)}}$ |
| **Secondary**| Calibration Error ($E_{\text{calib}}$)| $E_{\text{calib}} = \frac{1}{N_{\text{items}}} \sum_{i=1}^{N_{\text{items}}} |\text{Confidence}_{i,\text{norm}} - \text{Accuracy}_i|$ |
| **Secondary**| Multi-Vector Evidence Growth Index ($\text{EGI}$)| $\text{EGI} = \frac{1}{7} \sum_{j=1}^7 \frac{v_j^{\text{post}} - v_j^{\text{pre}}}{\max(0.01, 1 - v_j^{\text{pre}})}$ |
| **Secondary**| Persistence Rate ($P_{\text{task}}$) | Proportion of attempted complex problems completed without session abandonment. |

---

## 5. Statistical Analysis Plan for Small-N Studies

Because $N = 40$ ($n_T = 20, n_C = 20$), standard large-sample normal approximations may overestimate statistical power. The analysis uses exact non-parametric and bias-corrected small-N statistics.

### 5.1 Bias-Corrected Effect Size (Hedges' $g$)

To correct for the upward bias of Cohen's $d$ in small samples ($N < 50$), we apply the Hedges Small-Sample Correction Factor $J$:

```math
J = 1 - \frac{3}{4(n_T + n_C - 2) - 1} = 1 - \frac{3}{4(38) - 1} \approx 0.9801
```

```math
s_{\text{pooled}} = \sqrt{\frac{(n_T - 1)s_T^2 + (n_C - 1)s_C^2}{n_T + n_C - 2}}
```

```math
g^* = J \cdot \left( \frac{\bar{X}_T - \bar{X}_C}{s_{\text{pooled}}} \right)
```

### 5.2 Confidence Intervals & Significance Testing

- **95% Confidence Interval for Hedges' $g$**:
  ```math
  \text{SE}(g^*) = \sqrt{\frac{n_T + n_C}{n_T \cdot n_C} + \frac{(g^*)^2}{2(n_T + n_C)}}
  ```
  $$\text{CI}_{95\%} = g^* \pm 1.96 \cdot \text{SE}(g^*)$$
- **Hypothesis Testing**: Mann-Whitney U Test (Non-parametric) and Wilcoxon Signed-Rank Test for pre/post paired comparisons.
- **Statistical Significance Threshold**: $\alpha = 0.05$ (two-tailed).

---

## 6. Institutional Review Board (IRB) & Ethics Protocols

### 6.1 Minor Protection & DPDP §9 Compliance

Because study participants are minors (< 18 years old), the protocol strictly enforces IRB ethical standards and DPDP Act 2023 §9 statutory mandates (as specified in `docs/consent_architecture.md`).

1. **Dual Consent**:
   - **Verifiable Parental Consent (VPC)**: Obtained via DigiLocker / Aadhaar OTP signing from parent/guardian prior to study enrollment.
   - **Assent Form**: Written, age-appropriate assent obtained directly from student learners.
2. **Voluntary Participation & Right to Withdraw**:
   - Participants or parents may withdraw consent at any time without academic penalty. Withdrawal triggers automated data erasure within 24 hours.
3. **Data Anonymization**:
   - All assessment scores and telemetry are pseudonymized using randomly generated participant codes (`STUDENT_EXP_001` to `STUDENT_EXP_040`). No PII is visible to research analysts.
4. **Control Group Equity**:
   - Post study completion, control group participants are granted full free access to the Socratic AI Tutor platform for the remainder of the academic term to ensure equal educational opportunity.

---

## 7. Resource & Hardware Requirements

| Resource Category | Specification | Quantity / Scope |
| :--- | :--- | :--- |
| **Computing Hardware** | Student Tablets / Laptops with Chrome Browser | 40 Units |
| **Connectivity** | Minimum 2 Mbps Dedicated Broadband per Student | 40 Simultaneous Streams |
| **Local Facilitators** | Trained Educational Research Assistants | 2 Facilitators per Lab |
| **Assessment Platform**| Secure Digital Testing Platform (Lockdown Browser) | 40 Accounts |
| **Analytic Tools** | R / Python SciPy / statsmodels statistical environment | 1 Server Environment |

---

## 8. Week-by-Week Implementation Schedule

```
┌───────┬────────────────────────────────────────────────────────────────────────┐
│ Week  │ Planned Study Milestones                                               │
├───────┼────────────────────────────────────────────────────────────────────────┤
│ Wk 1  │ • IRB approval sign-off & DigiLocker parental consent collection.      │
│       │ • Baseline Pre-Assessment administration & randomization into groups.  │
├───────┼────────────────────────────────────────────────────────────────────────┤
│ Wk 2  │ • Active Learning Phase 1: Linear Equations module.                    │
│       │ • Treatment group receives Socratic hints; Control gets static key.   │
│       │ • Telemetry logging for Evidence Vectors v1, v2, v5, v6.              │
├───────┼────────────────────────────────────────────────────────────────────────┤
│ Wk 3  │ • Active Learning Phase 2: Quadratics & Systems module.                │
│       │ • Timed Feynman reflections evaluated for v4 (Explanation) & v3.       │
├───────┼────────────────────────────────────────────────────────────────────────┤
│ Wk 4  │ • Post-Assessment administration.                                      │
│       │ • Metacognition survey & usability exit interviews.                    │
├───────┼────────────────────────────────────────────────────────────────────────┤
│ Wk 6  │ • Delayed Retention Assessment (14-day follow up for Vector v7).       │
│       │ • Final statistical analysis (Hedges' g, EGI, Mann-Whitney U).         │
└───────┴────────────────────────────────────────────────────────────────────────┘
```
