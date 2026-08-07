import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
BASE_DIR = r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH"

def verify_completeness():
    print("==================================================")
    print("       COMPLETENESS VERIFICATION SCRIPT")
    print("==================================================")
    
    # 1. Architecture Check
    arch_path = os.path.join(BASE_DIR, "architecture.md")
    with open(arch_path, "r", encoding="utf-8") as f:
        arch_text = f.read()
        
    print("\n--- ARCHITECTURE.MD CHECKS ---")
    
    # Check §§7-12 sections
    for sec_num in [7, 8, 9, 10, 11, 12]:
        found = re.search(fr"## {sec_num}\.", arch_text) or re.search(fr"## §{sec_num}", arch_text) or re.search(fr"## {sec_num}\s", arch_text)
        print(f"Section {sec_num} header present: {bool(found)}")

    # Check formulas in arch
    formulas = [
        ("S_t POMDP Vector", r"S_t\s*="),
        ("PoTI Formula", r"\text\{PoTI\}|PoTI\s*="),
        ("Reward Formula R", r"R\s*=\s*w_1"),
        ("P(correct) Formula", r"P\(\\text\{correct\}\)|P\(correct\)"),
        ("phi Formula", r"\\phi\s*=\s*1\s*-\s*P\(correct\)"),
        ("Poincaré distance formula", r"d_\{\\mathbb\{B\}\}")
    ]
    for name, pattern in formulas:
        match = re.search(pattern, arch_text)
        print(f"Formula [{name}]: {'FOUND' if match else 'MISSING'}")

    # Check citations [1]-[11]
    print("\n--- CITATION CHECKS (architecture.md) ---")
    for i in range(1, 12):
        if i == 6:
            continue # [6] was not in original request citations list or optional
        cite_str = f"[{i}]"
        present = cite_str in arch_text
        print(f"Citation {cite_str}: {'FOUND' if present else 'MISSING'}")

    # Check Open Questions in architecture.md
    print("\n--- OPEN QUESTIONS CHECKS ---")
    oq_75 = "7.5" in arch_text or "three-layer hybrid adds real engineering surface area" in arch_text or "Open question" in arch_text
    oq_85 = "8.5" in arch_text or "weights w1" in arch_text or "weights $w_1" in arch_text or "calibration exercise" in arch_text
    print(f"Open Question §7.5 callout present: {oq_75}")
    print(f"Open Question §8.5 callout present: {oq_85}")

    # Check Failure-mode table in architecture.md (§10)
    print("\n--- FAILURE-MODE TABLE (architecture.md §10) ---")
    failure_modes = [
        "Reward hacking",
        "Hallucinated",
        "Sycophantic",
        "Turing Novice",
        "Fake personalization",
        "Challenge miscalibration",
        "Dependency on hints",
        "Hidden curriculum collapse"
    ]
    for fm in failure_modes:
        print(f"Failure mode [{fm}]: {'FOUND' if fm in arch_text else 'MISSING'}")

    # Check TRD schemas and code blocks
    trd_path = os.path.join(BASE_DIR, "TRD.md")
    with open(trd_path, "r", encoding="utf-8") as f:
        trd_text = f.read()

    print("\n--- TRD.MD CHECKS ---")
    trd_items = [
        ("Neo4j Misconception Schema", ":Misconception"),
        ("POMDP State Vector schema/code", "langgraph_state_schema"),
        ("Model Independence Router", "model_independence_router"),
        ("Notification Scheduler", "notification_scheduler"),
        ("Poincaré Cold-Start", "poincare_cold_start"),
        ("Reward Engine Calculator", "reward_engine_calculator")
    ]
    for name, substring in trd_items:
        print(f"TRD Item [{name}]: {'FOUND' if substring in trd_text else 'MISSING'}")

    # Check PRD features
    prd_path = os.path.join(BASE_DIR, "PRD.md")
    with open(prd_path, "r", encoding="utf-8") as f:
        prd_text = f.read()

    print("\n--- PRD.MD CHECKS ---")
    prd_features = ["F8", "F9", "F10", "F11", "F12", "F13"]
    for f_id in prd_features:
        print(f"PRD Feature [{f_id}]: {'FOUND' if f_id in prd_text else 'MISSING'}")

    # Check Roadmap phases
    roadmap_path = os.path.join(BASE_DIR, "Roadmap.md")
    with open(roadmap_path, "r", encoding="utf-8") as f:
        roadmap_text = f.read()

    print("\n--- ROADMAP.MD CHECKS ---")
    roadmap_items = [
        ("Phase 5 / D5 deliverables", "Phase 5"),
        ("Phase 6 / D6 deliverables", "Phase 6"),
        ("Phase 7 / D7 deliverables", "Phase 7"),
        ("Layer (a)+(c) in early phase", "Layer (a)") or ("layers (a)" in roadmap_text.lower()),
        ("Layer (b) deferred", "layer (b)") or ("latent" in roadmap_text.lower())
    ]
    for name, item in roadmap_items:
        if isinstance(item, bool):
            print(f"Roadmap Item [{name}]: {'FOUND' if item else 'MISSING'}")
        else:
            print(f"Roadmap Item [{name}]: {'FOUND' if item in roadmap_text else 'MISSING'}")

    # Check State.md entries
    state_path = os.path.join(BASE_DIR, "State.md")
    with open(state_path, "r", encoding="utf-8") as f:
        state_text = f.read()

    print("\n--- STATE.MD CHECKS ---")
    state_subsystems = [
        "Learner Model",
        "Reward Function Engine",
        "ZPD / Difficulty Calibration",
        "Failure-Mode Detection",
        "Evaluation & Analytics",
        "Metacognition Engine"
    ]
    for ss in state_subsystems:
        print(f"State Subsystem [{ss}]: {'FOUND' if ss in state_text else 'MISSING'}")

    # Check context.md entries
    context_path = os.path.join(BASE_DIR, "context.md")
    with open(context_path, "r", encoding="utf-8") as f:
        context_text = f.read()

    print("\n--- CONTEXT.MD CHECKS ---")
    context_rules = [
        ("Model Independence Rule (§8.4)", "model-independence") or ("8.4" in context_text),
        ("Reward Blocklist (§8.2)", "blocklist") or ("8.2" in context_text),
        ("Notification Scheduling Constraint (§9.2)", "notification") or ("9.2" in context_text)
    ]
    for name, item in context_rules:
        if isinstance(item, bool):
            print(f"Context Constraint [{name}]: {'FOUND' if item else 'MISSING'}")
        else:
            print(f"Context Constraint [{name}]: {'FOUND' if item in context_text else 'MISSING'}")

if __name__ == "__main__":
    verify_completeness()
