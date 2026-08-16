# DPDP-Compliant Consent Architecture v2.0

## 1. Executive Summary & Regulatory Framework

This document details the architectural specification for data consent, privacy protection, identity verification, and telemetry minimization in compliance with India's **Digital Personal Data Protection (DPDP) Act 2023**. 

The platform caters to K-12 and higher education learners across India. Under Section 9 of the DPDP Act 2023, individuals under 18 years of age are classified as children, mandating verifiable parental/legal guardian consent prior to processing any personal data.

### 1.1 DPDP Act 2023 Compliance Matrix

| Section | Statutory Requirement | Architectural Implementation |
| :--- | :--- | :--- |
| **§5 (Notice)** | Pre-consent notice must be presented in clear, plain language in English + 22 Scheduled Indian Languages. | Multi-lingual Notice Engine rendering itemized consent requests with granular toggles (Itemized Consent Schema v2). |
| **§6 (Consent)** | Consent must be free, specific, informed, unconditional, and unambiguous with clear affirmative action. | Cryptographically signed Consent Records stored in an immutable audit ledger (`consent_ledger_v2`). |
| **§6(4) (Revocation)** | Data principal has the right to withdraw consent with ease comparable to granting consent. | 1-Click Parental Revocation API triggering synchronous session teardown & asynchronous PII purge pipeline within 24 hours. |
| **§9(1) (Parental Consent)** | Obligation to obtain verifiable consent of parent/legal guardian prior to processing child (<18) data. | DigiLocker/APAAR integration + OTP-verified Parental Consent Gateway issuing signed JWT Parent Authorization Tokens. |
| **§9(2) (Behavioral Tracking)** | Prohibition of tracking, behavioral monitoring, or targeted advertising directed at children. | Zero-Targeting Telemetry Pipeline with real-time field suppression, prompt anonymization, and prompt-injection-safe PII scrubbing. |

---

## 2. Age-Gate Implementation Specification

The Age-Gate acts as the initial entry filter for all registration and session initialization flows. It enforces zero-trust age classification prior to any telemetry collection or feature activation.

### 2.1 Age Classification & Workflow Routing

```
               [ User Registration / Authentication ]
                                  │
                                  ▼
                     [ DOB Input & Age Check ]
                                  │
       ┌──────────────────────────┼──────────────────────────┐
       ▼                          ▼                          ▼
 [ Age < 13 Years ]       [ 13 ≤ Age < 18 ]          [ Age ≥ 18 ]
  "Strict Child"            "Minor Learner"           "Adult Learner"
       │                          │                          │
       ▼                          ▼                          ▼
Mandatory Full Verifiable  Parental Notice & Consent   Direct Self-Consent
Parental Consent (VPC)     Grant via Guardian OTP    OIDC / DigiLocker
(DigiLocker / Aadhaar)     or DigiLocker Signoff
```

### 2.2 Server-Side Verification Protocol

1. **Client Submission**: Client sends ISO 8601 Date of Birth (`YYYY-MM-DD`) over TLS 1.3 to `/api/v2/auth/age-gate`.
2. **Server-Side Evaluation**: The server evaluates age using current UTC timestamp:
   ```math
   \text{Age}_{\text{years}} = \left\lfloor \frac{\text{Timestamp}_{\text{current}} - \text{Timestamp}_{\text{DOB}}}{365.2425 \times 86400} \right\rfloor
   ```
3. **Session Token Issuance**: Server issues an ephemeral `AgeGateToken` (expiry 15 minutes) signed using HMAC-SHA256 with key rotation every 24 hours.

```json
{
  "alg": "HS256",
  "typ": "JWT"
}
.
{
  "sub": "anon_usr_9f8a3b12",
  "age_category": "MINOR_UNDER_18",
  "requires_vpc": true,
  "iat": 1770574800,
  "exp": 1770575700,
  "iss": "sih-consent-engine-v2",
  "nonce": "c9a4e210-9b34-4e2b-b8a2-710892f39871"
}
```

---

## 3. Verifiable Parental Consent (VPC) Flow

### 3.1 Step-by-Step Sequence Flow

```
Learner (Child)         Platform API        Parent / Guardian       DigiLocker / Aadhaar
      │                      │                      │                        │
      │── 1. Enter DOB ─────>│                      │                        │
      │<─ 2. Request Parent ─│                      │                        │
      │   Contact Info       │                      │                        │
      │                      │                      │                        │
      │── 3. Submit Parent ─>│                      │                        │
      │   Phone / Email / ID │── 4. Send Consent ──>│                        │
      │                      │      Link via SMS    │                        │
      │                      │                      │── 5. Open Notice & ───>│
      │                      │                      │      Verify Identity   │
      │                      │                      │<─ 6. Auth Token ───────│
      │                      │                      │                        │
      │                      │<─ 7. Approve Consent ─│                        │
      │                      │      Sign Payload    │                        │
      │<─ 8. Session Active ─│                      │                        │
```

### 3.2 Data Collected During Consent Flow

1. **Parent / Guardian Details**:
   - Full Legal Name (encrypted at rest using AES-256-GCM).
   - Mobile Number (hashed using SHA-256 with per-user salt for lookup; raw number stored in KMS-wrapped vault).
   - Email Address (optional, encrypted).
   - Relationship to Child (`MOTHER`, `FATHER`, `LEGAL_GUARDIAN`).
2. **Verification Artifacts**:
   - DigiLocker Verification Transaction ID or Aadhaar Virtual ID (VID) Auth Transaction Reference.
   - OTP Verification Timestamp & IP Subnet (masked `/24`).
3. **Child Binding**:
   - Platform Pseudonymous Child Identifier (`child_uuid`). No raw child PII stored in consent ledger.

### 3.3 Consent Record JSON Schema (`consent_record_v2.json`)

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "ConsentRecordV2",
  "type": "object",
  "required": [
    "consent_id",
    "version",
    "timestamp",
    "parent_identifier_hash",
    "child_uuid",
    "age_category",
    "jurisdiction",
    "granted_scopes",
    "verification_method",
    "digital_signature"
  ],
  "properties": {
    "consent_id": { "type": "string", "format": "uuid" },
    "version": { "type": "string", "const": "2.0" },
    "timestamp": { "type": "string", "format": "date-time" },
    "parent_identifier_hash": { "type": "string", "pattern": "^[a-f0-9]{64}$" },
    "child_uuid": { "type": "string", "format": "uuid" },
    "age_category": { "type": "string", "enum": ["CHILD_UNDER_13", "MINOR_13_TO_18", "ADULT_18_PLUS"] },
    "jurisdiction": { "type": "string", "const": "IN_DPDP_2023" },
    "granted_scopes": {
      "type": "array",
      "items": {
        "type": "string",
        "enum": [
          "TELEMETRY_COMPETENCE_EVIDENCE_TRACKING",
          "TELEMETRY_MASTERY_TRACKING",
          "SOCRATIC_TUTOR_INTERACTION",
          "SYMBOLIC_MATH_VERIFICATION",
          "PROGRESS_ANALYTICS_TEACHER_VIEW"
        ]
      }
    },
    "verification_method": {
      "type": "object",
      "required": ["type", "transaction_ref"],
      "properties": {
        "type": { "type": "string", "enum": ["DIGILOCKER_OIDC", "AADHAAR_OTP", "APAAR_PARENT_LINK"] },
        "transaction_ref": { "type": "string" },
        "auth_timestamp": { "type": "string", "format": "date-time" }
      }
    },
    "digital_signature": {
      "type": "object",
      "required": ["algorithm", "signature_value", "public_key_id"],
      "properties": {
        "algorithm": { "type": "string", "const": "ECDSA_P256_SHA256" },
        "signature_value": { "type": "string" },
        "public_key_id": { "type": "string" }
      }
    }
  }
}
```

### 3.4 Consent Revocation Mechanism

- **Parent Portal**: Parents access the Consent Management Dashboard via standard OTP or DigiLocker login.
- **Synchronous Execution**: Calling `POST /api/v2/consent/revoke` revokes active JWT tokens for `child_uuid` within **< 5 seconds**.
- **Asynchronous Data Scrubbing**:
  1. Sets record state in `consent_ledger_v2` to `REVOKED`.
  2. Publishes event `consent.revoked` to Apache Kafka topic `privacy-compliance-events`.
  3. Triggers automated purge pipeline to delete chat logs, session embeddings, and transient student state within **24 hours**.

---

## 4. Data Minimization Specification for Under-18 Telemetry

### 4.1 Telemetry Field Matrix (Collected vs. Suppressed)

| Field Category | Specific Field Name | Treatment for Under-18 Learners | Rationale & Handling |
| :--- | :--- | :--- | :--- |
| **Identity** | Real Name, Email, Phone | **SUPPRESSED** | Replaced by synthetic pseudonymous UUID (`child_uuid`). |
| **Network** | IP Address | **SUPPRESSED** | Truncated to `/24` subnet at ingress; omitted from persistent storage. |
| **Device** | MAC Address, IMEI, Device Serial | **SUPPRESSED** | Stripped at API gateway. Standard browser User-Agent normalized to coarse OS/browser family. |
| **Location** | GPS Coordinates, Fine Location | **SUPPRESSED** | Omitted entirely. District-level metadata derived only via school/org token if explicitly provided. |
| **Media** | Raw Audio / Video Transcripts | **SUPPRESSED** | Speech converted client-side or transiently processed without saving raw audio files. |
| **Interaction** | Item Response Vector | **COLLECTED** | Problem ID, pass/fail state, attempt duration, timestamp (coarsened to minute boundary). |
| **Pedagogical** | ZPD Difficulty Level, Skill Score | **COLLECTED** | Non-PII numerical estimates required for POMDP adaptive tutor operation. |
| **Socratic Chat**| Prompt & Model Response Text | **ANONYMIZED** | Scrubbed via regex/NER filter for names, numbers, locations before storing in debug logs. |

### 4.2 Data Retention & Purge Schedule

```
  Session Telemetry         Aggregated Capability Evidence State        Audit Consent Records
   [ Active Storage ]                  [ Analytic Warehouse ]                [ Immutable Ledger ]
        │                                       │                                     │
        │ Retained: 30 Days                     │ Retained: 365 Days                  │ Retained: Mandatory 7 Years
        ▼                                       ▼                                     ▼
  Automated Daily Purge                   Anonymized & Rolled Up                 WORM Storage (Write-Once-Read-Many)
```

1. **Active Session Telemetry (Redis / PostgreSQL)**: Retained for **30 days** post-session for tutor context recovery, then purged.
2. **Aggregated Performance Metrics (ClickHouse / BigQuery)**: Retained for **365 days**; stored strictly with zero user-identifiable data, keyed only by `child_uuid`.
3. **Hard Account Deletion**: When an account erasure request is processed (or consent revoked), all records mapped to `child_uuid` are purged within **72 hours** across primary databases, secondary caches, and data lakes.

---

## 5. DigiLocker & APAAR Identity Integration

### 5.1 Architecture & Token Exchange

The system integrates with India's **DigiLocker** platform (national digital document repository) and **APAAR (Automated Permanent Academic Account Registry)** / **ABC (Academic Bank of Credits)** to verify parental identity, bind learner academic accounts, and securely route W3C Verifiable Credential packages representing **Evidence-Backed Capability Profiles**.

```
┌─────────────────┐       OAuth2 / OIDC       ┌────────────────────────┐
│  SIH Platform   │ ────────────────────────> │ DigiLocker Identity    │
│  Consent Engine │ <──────────────────────── │ Provider (Govt of IN)  │
└────────┬────────┘   Auth Code + PKCE Token  └────────────────────────┘
         │
         │ Verify Guardian Status
         ▼
┌────────────────────────┐
│ APAAR / ABC Registry   │ ──> Verifies Academic ID & School Enrollment Link
└────────────────────────┘
```

### 5.2 OIDC Token Exchange Payload (`/api/v2/auth/digilocker/callback`)

```json
{
  "grant_type": "authorization_code",
  "code": "dl_auth_code_9a87f1b2c3d4e5f6",
  "redirect_uri": "https://tutor.sih.gov.in/api/v2/auth/digilocker/callback",
  "client_id": "SIH_EDUTUTOR_PRODUCTION",
  "code_verifier": "dBjftJeZ4CVP-mB92K27uhbUJU1p1r_wW1gFWFOEjXk"
}
```

### 5.3 APAAR Linked Metadata Schema

```json
{
  "apaar_id_hash": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
  "academic_year": "2025-2026",
  "grade_level": 9,
  "school_dise_code": "09010100101",
  "guardian_verification_status": "VERIFIED_VIA_DIGILOCKER",
  "consent_token_ref": "c9a4e210-9b34-4e2b-b8a2-710892f39871"
}
```

---

## 6. Security & Auditability Specifications

1. **WORM Storage for Consent Ledger**: All consent records are written to a Write-Once-Read-Many storage bucket with Object Lock enabled for **7 years** to satisfy DPDP legal compliance audits.
2. **Encryption Standards**:
   - In Transit: TLS 1.3 with AES-256-GCM cipher suites only.
   - At Rest: AES-256 envelope encryption with keys rotated annually via AWS KMS / HashiCorp Vault.
3. **Third-Party Data Isolation**: Zero learner telemetry or consent data is shared with third-party LLM providers (e.g. OpenAI/Anthropic). All model invocations utilize zero-data-retention APIs over private endpoints with internal PII sanitization pre-filtering.
