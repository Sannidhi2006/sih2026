import re
import os
import json
import sys

BASE_DIR = r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH"
DOCS = ["PRD.md", "TRD.md", "architecture.md", "Roadmap.md", "State.md", "context.md", "review_analysis.md"]

def check_document_versions():
    print("=== CHECKING DOCUMENT VERSIONS ===")
    expected_versions = {
        "PRD.md": "1.5.0",
        "TRD.md": "1.5.0",
        "architecture.md": "1.6.0",
        "Roadmap.md": "1.4.0",
        "State.md": "1.6.0",
        "context.md": "1.6.0"
    }
    
    results = {}
    for doc, expected in expected_versions.items():
        path = os.path.join(BASE_DIR, doc)
        if not os.path.exists(path):
            results[doc] = (False, "File missing")
            continue
        with open(path, "r", encoding="utf-8") as f:
            content = f.read(2000)
        match = re.search(r"\*\*Document Version\*\*:\s*([0-9\.]+)", content)
        if match:
            ver = match.group(1)
            results[doc] = (ver == expected, f"Found {ver}, expected {expected}")
        else:
            results[doc] = (False, "Version string not found in header")
            
    for doc, (status, msg) in results.items():
        print(f"[{'PASS' if status else 'FAIL'}] {doc}: {msg}")
    return results

def check_24_items_presence():
    print("\n=== CHECKING 24 TECHNICAL ITEMS PRESENCE ACROSS ALL 6 DOCS ===")
    items = [f"Item {i}" for i in range(1, 25)]
    doc_list = ["PRD.md", "TRD.md", "architecture.md", "Roadmap.md", "State.md", "context.md"]
    
    item_matrix = {item: {} for item in items}
    
    for doc in doc_list:
        path = os.path.join(BASE_DIR, doc)
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        for item in items:
            # Match "Item X" or "Item X " or "Item X)" or "(Item X"
            pattern = r"\b" + re.escape(item) + r"\b"
            matches = len(re.findall(pattern, content))
            item_matrix[item][doc] = matches
            
    missing_items = []
    for item, counts in item_matrix.items():
        missing_in = [doc for doc, c in counts.items() if c == 0]
        if missing_in:
            missing_items.append((item, missing_in))
            print(f"[FAIL] {item} missing in: {missing_in}")
        else:
            total_refs = sum(counts.values())
            print(f"[PASS] {item}: present across all 6 docs (Total refs: {total_refs})")
            
    return missing_items

def check_latex_formatting():
    print("\n=== CHECKING LATEX SINGLE-DOLLAR $..$ FORMATTING & SYNTAX ===")
    dollar_issues = []
    for doc in DOCS:
        path = os.path.join(BASE_DIR, doc)
        if not os.path.exists(path):
            continue
        with open(path, "r", encoding="utf-8") as f:
            lines = f.readlines()
            
        in_code_block = False
        for line_num, line in enumerate(lines, 1):
            if line.strip().startswith("```"):
                in_code_block = not in_code_block
                continue
            if in_code_block:
                continue
                
            # Check for unclosed $ on line (excluding $$)
            # Replace $$ with placeholder
            line_clean = line.replace("$$", "")
            dollars = line_clean.count("$")
            if dollars % 2 != 0:
                dollar_issues.append((doc, line_num, line.strip()))
                
    if dollar_issues:
        print(f"[FAIL] Found {len(dollar_issues)} lines with unbalanced inline $ LaTeX math:")
        for doc, lnum, snippet in dollar_issues[:10]:
            print(f"  {doc}:{lnum} -> {snippet}")
    else:
        print("[PASS] All inline $ LaTeX math blocks are properly balanced across all documents.")
        
    return dollar_issues

def check_placeholders_and_anti_cheating():
    print("\n=== ANTI-CHEATING & INTEGRITY FORENSIC CHECK ===")
    prohibited = ["TODO", "FIXME", "XXX", "HACK", "placeholder", "mock implementation", "stub", "return null", "raise NotImplementedError", "unimplemented!()"]
    
    findings = []
    for doc in DOCS:
        path = os.path.join(BASE_DIR, doc)
        if not os.path.exists(path):
            continue
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
            
        for term in prohibited:
            pattern = r"\b" + re.escape(term) + r"\b"
            matches = re.findall(pattern, content, flags=re.IGNORECASE)
            if matches:
                # Find line numbers
                for line_num, line in enumerate(content.splitlines(), 1):
                    if re.search(pattern, line, flags=re.IGNORECASE):
                        findings.append((doc, line_num, term, line.strip()))
                        
    if findings:
        print(f"[FAIL] Found {len(findings)} potential placeholder/mock/TODO instances:")
        for doc, lnum, term, line in findings[:15]:
            print(f"  {doc}:{lnum} ({term}): {line}")
    else:
        print("[PASS] ZERO placeholders, TODOs, or mock implementations found across project documents!")
        
    return findings

def check_schemas_and_contracts():
    print("\n=== CHECKING SCHEMAS AND SMART CONTRACTS DEFINITIONS ===")
    schemas = [
        "HyperspaceDBNodeIndexingSpec", "tee_unikernel_attestation_schema.json",
        "tlsnotary_provenance_schema.json", "vLLMSpeculativeDecodingConfig",
        "DigiLockerAPISetuPayload", "NTKTAgenticBKTFusionStateSpec",
        "AWQEXL2QuantizationSpec", "open_campus_did_schema.json",
        "pir_rag_query_schema.json", "LobotomizedTuringNoviceConstraints",
        "gensyn_verde_pol_schema.json", "skp_curriculum_schema.json",
        "bittensor_subnet_spec.json", "nexus_zkvm_proof_schema.json",
        "learner_data_dao_schema.json", "LockFreeUAMCTSRolloutSpec",
        "fhe_latent_probe_schema.json", "browser_decay_extension_schema.json",
        "CurriculumPDFDAGParsingSpec", "BiometricHesitationTelemetryPayload",
        "FederatedMisconceptionCLusteringSpec", "zkml_rag_integrity_schema.json"
    ]
    
    contracts = [
        "ITeeBindingContract", "ITLSNotaryVerifier", "IOpenCampusDIDRegistry.sol",
        "IPirResponseVerifier", "EmployerEscrowVault.sol", "IGensynVerdePoL.sol",
        "ISKPTokenomics.sol", "INexusZkvmVerifier", "ILearnerDataDAO.sol",
        "IZkmlRagIntegrityVerifier"
    ]
    
    path_trd = os.path.join(BASE_DIR, "TRD.md")
    path_arch = os.path.join(BASE_DIR, "architecture.md")
    
    with open(path_trd, "r", encoding="utf-8") as f:
        trd_text = f.read()
    with open(path_arch, "r", encoding="utf-8") as f:
        arch_text = f.read()
        
    combined = trd_text + "\n" + arch_text
    
    missing_schemas = []
    for s in schemas:
        if s not in combined:
            missing_schemas.append(s)
            
    missing_contracts = []
    for c in contracts:
        if c not in combined:
            missing_contracts.append(c)
            
    if missing_schemas:
        print(f"[FAIL] Missing schema definitions: {missing_schemas}")
    else:
        print(f"[PASS] All {len(schemas)} primary JSON schemas & specs are explicitly defined in TRD.md/architecture.md.")
        
    if missing_contracts:
        print(f"[FAIL] Missing contract definitions: {missing_contracts}")
    else:
        print(f"[PASS] All {len(contracts)} Cairo/Solidity/Rust smart contracts & verifier interfaces are explicitly defined in TRD.md/architecture.md.")

if __name__ == "__main__":
    check_document_versions()
    check_24_items_presence()
    check_latex_formatting()
    check_placeholders_and_anti_cheating()
    check_schemas_and_contracts()
