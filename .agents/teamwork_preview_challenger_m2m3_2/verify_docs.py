import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

project_root = r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH"
doc_files = [
    "PRD.md",
    "TRD.md",
    "architecture.md",
    "Roadmap.md",
    "State.md",
    "context.md"
]

results = {}

print("=== STARTING EMPIRICAL DOCUMENTATION VERIFICATION ===")

# Check 1: File Existence & Size
print("\n--- 1. FILE EXISTENCE & SIZE CHECK ---")
for doc in doc_files:
    full_path = os.path.join(project_root, doc)
    if os.path.exists(full_path):
        size = os.path.getsize(full_path)
        with open(full_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
        print(f"✅ {doc}: Exists ({size} bytes, {len(lines)} lines)")
        results[doc] = {"exists": True, "size": size, "lines": len(lines), "content": "".join(lines)}
    else:
        print(f"❌ {doc}: MISSING!")
        results[doc] = {"exists": False}

# Check 2: Markdown Syntax Verification
print("\n--- 2. MARKDOWN SYNTAX VERIFICATION ---")
for doc, info in results.items():
    if not info.get("exists"):
        continue
    content = info["content"]
    
    # Check unclosed code blocks
    code_block_fence = re.findall(r"^```", content, re.MULTILINE)
    unclosed_code_blocks = len(code_block_fence) % 2 != 0
    
    # Check header format
    headers = re.findall(r"^#{1,6}\s+.+", content, re.MULTILINE)
    
    # Check tables
    table_rows = re.findall(r"^\s*\|.+\|\s*$", content, re.MULTILINE)
    
    # Check for raw broken html or unclosed tags
    unclosed_tags = []
    
    print(f"📄 {doc}:")
    print(f"  - Code block fences (```): {len(code_block_fence)} ({'PASS' if not unclosed_code_blocks else 'FAIL (Unclosed block)'})")
    print(f"  - Headers found: {len(headers)}")
    print(f"  - Table rows found: {len(table_rows)}")
    info["md_valid"] = not unclosed_code_blocks

# Check 3: Architecture Dedicated Sections
print("\n--- 3. ARCHITECTURE DEDICATED SECTIONS CHECK ---")
arch_content = results.get("architecture.md", {}).get("content", "")

sections_to_check = {
    "Multi-Agent Engine": [r"Multi-Agent Engine Architecture", r"LangGraph Orchestration"],
    "ZKP Skill Vault": [r"ZKP Skill Vault", r"GCP Confidential Space Enclave Pipeline", r"zk-STARKs"],
    "Ontology Engine": [r"Continuous Ontology Engine", r"Neo4j Hybrid Graph-Vector DB"]
}

for section, keywords in sections_to_check.items():
    found = all(re.search(kw, arch_content, re.IGNORECASE) for kw in keywords)
    print(f"  - Section '{section}': {'✅ FOUND' if found else '❌ MISSING'}")

# Check 4: Concrete Real-World Tech Recommendations in architecture.md
print("\n--- 4. CONCRETE REAL-WORLD TECH RECOMMENDATIONS ---")
tech_checks = {
    "Cloud Enclave": [r"GCP Confidential Space", r"AMD SEV-SNP", r"GCP KMS", r"Workload Identity"],
    "Multi-Agent Framework": [r"LangGraph", r"Redis"],
    "Ontology / Database": [r"Neo4j", r"Vector Search", r"Poincaré"],
    "ZKP Protocol": [r"zk-STARKs", r"StarkWare", r"Cairo"],
    "Evaluation / Defense": [r"Epistemic RAG", r"Cohere", r"BGE"],
    "API Layer": [r"GraphQL", r"FastAPI"]
}

for tech_cat, keywords in tech_checks.items():
    found_kws = [kw for kw in keywords if re.search(kw, arch_content, re.IGNORECASE)]
    print(f"  - {tech_cat}: Found ({', '.join(found_kws)}) out of ({', '.join(keywords)}) - {'✅ PASS' if len(found_kws) == len(keywords) else 'PARTIAL'}")

# Check 5: 4 Mandatory User Architecture Decisions Across All 6 Docs
print("\n--- 5. MANDATORY USER ARCHITECTURE DECISIONS COMPLIANCE ACROSS ALL 6 DOCS ---")
mandatory_decisions = {
    "Decision 1: GCP Confidential Space": r"GCP Confidential Space",
    "Decision 2: Neo4j Hybrid Graph-Vector DB": r"Neo4j",
    "Decision 3: LangGraph Multi-Agent Orchestration": r"LangGraph",
    "Decision 4: zk-STARKs (StarkWare / Cairo)": r"zk-STARKs|Cairo"
}

for decision, pattern in mandatory_decisions.items():
    print(f"\n🔍 Checking {decision}:")
    for doc in doc_files:
        content = results.get(doc, {}).get("content", "")
        matches = len(re.findall(pattern, content, re.IGNORECASE))
        print(f"  - {doc}: {matches} occurrences ({'✅ MATCH' if matches > 0 else '❌ NOT FOUND'})")

# Check for Contradictions / Deviations (e.g. AWS Nitro as primary enclave, zk-SNARKs/Groth16 as primary ZKP, CrewAI/AutoGen as primary agent, Qdrant/Pinecone as primary DB)
print("\n--- 6. CONTRADICTION & DEVIATION AUDIT ---")
deviations = {
    "AWS Nitro as Primary Enclave": r"AWS Nitro (?:is selected as|primary enclave)",
    "zk-SNARKs as Primary ZKP": r"zk-SNARKs (?:is selected as|primary ZKP)",
    "Groth16 as Primary ZKP": r"Groth16 (?:is selected as|primary ZKP)",
    "CrewAI / AutoGen as Primary Agent": r"(CrewAI|AutoGen) (?:is selected as|primary agent)",
    "Pinecone / Qdrant as Primary DB": r"(Pinecone|Qdrant) (?:is selected as|primary database)"
}

for dev_name, pattern in deviations.items():
    found_any = False
    for doc in doc_files:
        content = results.get(doc, {}).get("content", "")
        if re.search(pattern, content, re.IGNORECASE):
            print(f"  ⚠️ CONTRADICTION DETECTED in {doc}: {dev_name}")
            found_any = True
    if not found_any:
        print(f"  ✅ No deviation found for: {dev_name}")

print("\n=== VERIFICATION COMPLETE ===")
