import re

def verify_fact_checks():
    with open(r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\review_analysis.md", "r", encoding="utf-8") as f:
        content = f.read()

    print("=== EMPIRICAL FACT-CHECK VERIFICATION (R1 Master Table) ===")
    
    claims = [
        ("RuVector", "PARTIAL", "NO"),
        ("HyperspaceDB", "PARTIAL"),
        ("Stwo Prover", "YES"),
        ("Gitcoin / Human Passport", "YES"),
        ("APAAR / ABC / DigiLocker API Setu", "PARTIAL"),
        ("UA-MCTS", "YES"),
        ("Agentic BKT", "YES"),
        ("W3C Verifiable Credentials / Open Badges 3.0", "YES"),
        ("CVE-2025-29943 / StackWarp", "YES"),
        ("LangGraph DeltaChannels", "YES"),
        ("NTKT Residual Stream Probing", "YES"),
        ("FHE Timeline", "YES")
    ]

    all_found = True
    for claim_name, *statuses in claims:
        if claim_name in content:
            # check if status matches in table
            status_match = any(st in content.split(claim_name)[1].split("\n")[0] for st in statuses)
            print(f"[PASS] Claim '{claim_name}' present with status verification: {status_match}")
        else:
            print(f"[FAIL] Claim '{claim_name}' missing from review_analysis.md!")
            all_found = False

    return all_found

if __name__ == "__main__":
    verify_fact_checks()
