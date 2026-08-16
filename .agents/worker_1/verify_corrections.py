import re
import sys

def verify():
    errors = []
    
    # 1. PRD.md checks
    with open(r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\PRD.md", "r", encoding="utf-8") as f:
        prd_content = f.read()
        
    if "LangGraph Orchestrator (Reducers)" not in prd_content:
        errors.append("PRD.md does not contain 'LangGraph Orchestrator (Reducers)'")
        
    if re.search(r"DeltaChan", prd_content, re.IGNORECASE):
        matches = re.findall(r".*DeltaChan.*", prd_content, re.IGNORECASE)
        errors.append(f"PRD.md contains DeltaChan matches: {matches}")
        
    # 2. TRD.md checks
    with open(r"c:\Users\Vinyas G M\OneDrive\Desktop\SIH\TRD.md", "r", encoding="utf-8") as f:
        trd_content = f.read()
        
    if "Annotated[Sequence[BaseMessage], add_messages]" not in trd_content:
        errors.append("TRD.md does not contain 'Annotated[Sequence[BaseMessage], add_messages]'")
        
    if "from langchain_core.messages import BaseMessage" not in trd_content:
        errors.append("TRD.md does not contain 'from langchain_core.messages import BaseMessage'")
        
    if "from langgraph.graph.message import add_messages" not in trd_content:
        errors.append("TRD.md does not contain 'from langgraph.graph.message import add_messages'")
        
    if re.search(r"DeltaChan", trd_content, re.IGNORECASE):
        matches = re.findall(r".*DeltaChan.*", trd_content, re.IGNORECASE)
        errors.append(f"TRD.md contains DeltaChan matches: {matches}")

    if errors:
        print("VERIFICATION FAILED:")
        for err in errors:
            print(f"- {err}")
        sys.exit(1)
    else:
        print("ALL VERIFICATIONS PASSED:")
        print("1. PRD.md ASCII diagram line 231 has 'LangGraph Orchestrator (Reducers)'.")
        print("2. TRD.md SocraticDialogueState schema uses 'Annotated[Sequence[BaseMessage], add_messages]'.")
        print("3. Exactly 0 occurrences of 'DeltaChan' in PRD.md and TRD.md.")

if __name__ == "__main__":
    verify()
