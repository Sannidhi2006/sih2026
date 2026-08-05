# The Learning Platform: System Architecture & Economic Protocol

## The Core Narrative
**The Platform is an omnivorous, lifelong Socratic engine.** 
It doesn't just "teach"—it perfectly calibrates cognitive friction to guarantee deep mastery and demonstrated transfer. It ingests the world's knowledge (via API, AI translation, or curation) and maps it to a single, persistent Learner Profile. As the learner struggles, fails, and ultimately synthesizes this knowledge, the platform acts as a **Permissioned Skill Vault**. It holds the cryptographically secure, un-gameable proof of their competence, packaging and routing these verifiable "Living Transcripts" strictly to the employers or institutions the user authorizes.

This is no longer just an EdTech product; it is a **self-regulating, mathematically verifiable economic protocol for human capital**.

## 1. The Core Infrastructure (Privacy & Compute)
*   **Secure Cloud Enclaves:** To balance massive LLM compute requirements with absolute self-sovereign privacy, the intelligence layer runs in cryptographically sealed cloud environments (e.g., AWS Nitro, GCP Confidential Space).
*   **Zero-Knowledge Proofs (ZKP):** The raw cognitive telemetry (the user's struggles, biometrics, and errors) is processed inside the enclave. The only data that leaves the enclave to enter the public Skill Vault is a mathematically verified ZKP that the user possesses the skill.

## 2. The Multi-Agent Pedagogical Engine
The system abandons single-LLM tutors in favor of a Multi-Agent orchestration framework.
*   **The Tutor Agent (System 1):** The sympathetic Socratic sparring partner that the user interacts with.
*   **The Director (System 2 / RL Agent):** Mathematically dictates the difficulty and novelty parameters based on the Learner Profile.
*   **The Red Team Agent (Adversary):** A hidden background critic that actively tries to poke holes in the learner's logic, feeding ruthless edge cases and counter-arguments into the Tutor's context window.

## 3. The Anti-Fragile Evaluation Matrix
Relying on a single LLM as a "Judge" is a fatal economic vulnerability due to prompt-injection and LLM sycophancy.
*   **Atomic Micro-Proofs:** We do not issue a monolithic, subjective "Grade". The system issues granular, atomic, verified micro-proofs.
*   **The Employer's Algorithm:** Employers query the Skill Vault and apply their own custom LLM logic to weight the micro-proofs based on their specific needs.
*   **The Epistemic Defense Triad:** To prevent the Red Team from hallucinating critiques on novel domains, it is constrained by:
    1.  *Epistemic RAG Constraints:* Critiques must be explicitly cited from the ingested curriculum.
    2.  *Socratic Deflection:* The AI attacks the learner's internal logical consistency rather than requiring absolute factual ground truth.
    3.  *Human Oracle Escalation:* Unresolvable disputes freeze the interaction and are escalated to a verified human expert bounty board.

## 4. The Ontology Engine: Decentralized Semantic Web
We reject rigid, centralized taxonomies for human knowledge. 
*   **Continuous Embedding Space:** All micro-proofs and ingested curricula are mapped as vectors in a continuous geometric space. 
*   **Probabilistic Matching:** When an employer queries for "React Architecture", the system doesn't look for keyword matches. It calculates the geometric distance between the user's verified micro-nodes and the employer's desired node, offering a highly accurate probabilistic match regardless of the curriculum's origin.

## 5. The Ultimate Verification: The Feynman Protocol
Answering an AI is insufficient for highest-tier credentialing. To unlock "Proof of Teaching" for a skill node, the user must teach it.
*   **The "Turing Novice" Simulation:** The user is matched asynchronously with a specialized LLM persona prompted to emulate the exact cognitive struggles and fallacies of a typical struggling learner. The expert must reverse-engineer the "novice's" misunderstanding to pass.

## 6. Cryptographic Half-Life & Temporal Decay
Credentials in the Skill Vault are not static degrees; they decay over time.
*   **The Micro-Friction UX:** Maintenance is achieved through a combination of two mechanisms:
    1.  *Push Notification Pop-Quizzes:* Occasional, 3-minute Socratic scenarios pushed to the user's phone to verify active recall.
    2.  *Pre-Requisite Gates:* When logging into the platform to learn an advanced skill, the system forces a quick review of the decaying foundational skill before unlocking new content.