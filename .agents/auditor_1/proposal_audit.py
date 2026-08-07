import re
import os

FILES = {
    "arch": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\architecture.md",
    "prd": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\PRD.md",
    "trd": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\TRD.md",
    "state": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\State.md",
    "context": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\context.md",
    "roadmap": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\Roadmap.md",
    "review": r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\review_analysis.md"
}

def read_file(key):
    with open(FILES[key], "r", encoding="utf-8") as f:
        return f.read()

def audit_proposals():
    print("=== PROPOSAL INTEGRITY AUDIT (Categories 1-13) ===")
    arch = read_file("arch")
    prd = read_file("prd")
    trd = read_file("trd")
    state = read_file("state")
    context = read_file("context")
    roadmap = read_file("roadmap")
    review = read_file("review")

    results = {}

    # Cat 1: Neo4j REJECT RuVector/HyperspaceDB
    cat1_review = "REJECT" in review.split("1. Neo4j -> RuVector")[1].split("2. Agentic BKT")[0]
    cat1_arch_neo4j = "Neo4j" in arch and "Poincaré" in arch
    cat1_ruvector_not_primary = "RuVector" not in arch.split("### Decision 1")[0] if "### Decision 1" in arch else True
    # Verify RuVector is only mentioned in Watchlist / review_analysis.md
    cat1_arch_ruvector_rejection = "RuVector" in review and ("Watchlist" in review or "REJECT" in review)
    results["Cat 1 (Graph DB: Neo4j Retained, RuVector REJECTED)"] = cat1_review and cat1_arch_neo4j and cat1_arch_ruvector_rejection

    # Cat 2: Agentic BKT (MODIFY - 3-agent verifier pipeline)
    cat2_review = "MODIFY" in review.split("2. Agentic BKT")[1].split("3. UA-MCTS")[0]
    cat2_arch = "Detect-Verify-Escalate" in arch or "3-Agent" in arch or "Agentic BKT" in arch
    results["Cat 2 (Agentic BKT: 3-Agent Verifier Pipeline MODIFIED)"] = cat2_review and cat2_arch

    # Cat 3: UA-MCTS (ADOPT - Uncertainty-Aware MCTS)
    cat3_review = "ADOPT" in review.split("3. UA-MCTS")[1].split("4. NTKT")[0]
    cat3_arch = "UA-MCTS" in arch or "Uncertainty-Aware" in arch
    results["Cat 3 (UA-MCTS Sycophancy Defense ADOPTED)"] = cat3_review and cat3_arch

    # Cat 4: NTKT Latent Stream Probing (DEFER)
    cat4_review = "DEFER" in review.split("4. NTKT")[1].split("5. Accelerated Stwo")[0]
    cat4_arch = "NTKT" in arch
    results["Cat 4 (NTKT Latent Stream Probing DEFERRED)"] = cat4_review and cat4_arch

    # Cat 5: Stwo Prover M31 (ADOPT)
    cat5_review = "ADOPT" in review.split("5. Accelerated Stwo")[1].split("6. W3C VC")[0]
    cat5_arch = "Stwo" in arch and "M31" in arch
    results["Cat 5 (Accelerated Stwo M31 Prover ADOPTED)"] = cat5_review and cat5_arch

    # Cat 6: W3C VC / Open Badges 3.0 (ADOPT)
    cat6_review = "ADOPT" in review.split("6. W3C VC")[1].split("7. Gitcoin")[0]
    cat6_arch = "W3C" in arch and ("Open Badges 3.0" in arch or "OB3.0" in arch)
    results["Cat 6 (W3C VC / Open Badges 3.0 ADOPTED)"] = cat6_review and cat6_arch

    # Cat 7: Gitcoin / Human Passport (ADOPT)
    cat7_review = "ADOPT" in review.split("7. Gitcoin")[1].split("8. APAAR")[0]
    cat7_arch = "Gitcoin" in arch or "Human Passport" in arch or "20.0" in arch
    results["Cat 7 (Gitcoin / Human Passport Sybil Resistance ADOPTED)"] = cat7_review and cat7_arch

    # Cat 8: APAAR / ABC / DigiLocker (MODIFY)
    cat8_review = "MODIFY" in review.split("8. APAAR")[1].split("9. Kafka")[0]
    cat8_arch = "APAAR" in arch and "DigiLocker" in arch
    results["Cat 8 (APAAR / ABC / DigiLocker DPI MODIFIED)"] = cat8_review and cat8_arch

    # Cat 9: Redpanda / Kafka (MODIFY)
    cat9_review = "MODIFY" in review.split("9. Kafka")[1].split("10. Hybrid Enclave")[0]
    cat9_arch = "Redpanda" in arch or "Kafka" in arch
    results["Cat 9 (Redis Double-Buffer + Redpanda Streaming MODIFIED)"] = cat9_review and cat9_arch

    # Cat 10: Hybrid Enclave Model (ADOPT)
    cat10_review = "ADOPT" in review.split("10. Hybrid Enclave")[1].split("11. Universal Basic Capital")[0]
    cat10_arch = "Hybrid Enclave" in arch or "offload" in arch.lower()
    results["Cat 10 (Hybrid Enclave Model ADOPTED)"] = cat10_review and cat10_arch

    # Cat 11: Universal Basic Capital / DeFi Oracle (REJECTED)
    cat11_review = "REJECT" in review.split("11. Universal Basic Capital")[1].split("12. Business Model")[0]
    # DeFi micro-loans must NOT be present in architecture.md as an active feature
    defi_in_arch = "DeFi" in arch or "Universal Basic Capital" in arch
    results["Cat 11 (Universal Basic Capital / DeFi Oracle REJECTED)"] = cat11_review and (not defi_in_arch)

    # Cat 12: Business Model & Moats (ADOPT)
    cat12_review = "ADOPT" in review.split("12. Business Model")[1].split("13. FHE")[0]
    cat12_arch = "Business Model" in arch or "Moats" in arch or "monetization" in arch.lower()
    results["Cat 12 (B2B Business Model & Moats ADOPTED)"] = cat12_review and cat12_arch

    # Cat 13: FHE Roadmap (DEFER)
    cat13_review = "DEFER" in review.split("13. FHE")[1]
    cat13_arch = "FHE" in arch or "Fully Homomorphic" in arch
    results["Cat 13 (FHE Roadmap DEFERRED)"] = cat13_review and cat13_arch

    print("\nPROPOSAL VERDICT VERIFICATION SUMMARY:")
    all_pass = True
    for cat, status in results.items():
        pass_str = "PASS" if status else "FAIL"
        if not status:
            all_pass = False
        print(f"[{pass_str}] {cat}")

    return all_pass

if __name__ == "__main__":
    audit_proposals()
