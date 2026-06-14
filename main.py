import os
import json
import sys
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
from langgraph.prebuilt import create_react_agent

from loader import load_document
from prompts import AGENT_GOAL_PROMPT
import tools as tools_module
from tools import get_tools, DOCUMENT_STORE

# ─────────────────────────────────────────────
# CONFIGURATION
# ─────────────────────────────────────────────

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    print("ERROR: GROQ_API_KEY not found in .env file.")
    sys.exit(1)

# ─────────────────────────────────────────────
# INITIALISE LLM
# ─────────────────────────────────────────────

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0,
    max_tokens=4096,
    api_key=GROQ_API_KEY,
)

# Inject LLM into tools module
tools_module.set_llm(llm)

# ─────────────────────────────────────────────
# BUILD AGENT
# ─────────────────────────────────────────────

agent = create_react_agent(
    model=llm,
    tools=get_tools(),
    prompt=AGENT_GOAL_PROMPT
)


# ─────────────────────────────────────────────
# PROCESS A SINGLE DOCUMENT
# ─────────────────────────────────────────────

def process_document(file_path: str) -> dict:
    """
    Full pipeline for one document:
    Load → Agent (Classify → Extract → Flag → Conflict → Route)
    """
    file_name = Path(file_path).name
    print(f"\n{'='*60}")
    print(f"  Processing: {file_name}")
    print(f"{'='*60}")

    # Step 1: Load document → plain text
    document_text = load_document(file_path)

    if document_text.startswith("ERROR"):
        print(f"  LOAD ERROR: {document_text}")
        return {"file": file_name, "status": "ERROR", "error": document_text}

    print(f"  Loaded. Characters: {len(document_text)}")

    # Step 2: Run through agent
    agent_input = f"""
Analyse this Indian legal document completely using all available tools.

File name: {file_name}

DOCUMENT TEXT:
{document_text[:5000]}
"""

    try:
        result = agent.invoke(
            {"messages": [HumanMessage(content=agent_input)]},
            config={"recursion_limit": 60},
        )

        # LangGraph returns list of messages — last one is agent final output
        output = result["messages"][-1].content

        # Step 3: Store summary for cross-document conflict detection
        tools_module.DOCUMENT_STORE.append({
            "file_name": file_name,
            "summary": output[:800]
        })

        print(f"  Done: {file_name}")

        return {
            "file": file_name,
            "status": "SUCCESS",
            "agent_output": output
        }

    except Exception as e:
        print(f"  AGENT ERROR on {file_name}: {str(e)}")
        return {
            "file": file_name,
            "status": "ERROR",
            "error": str(e)
        }


# ─────────────────────────────────────────────
# PROCESS A BATCH
# ─────────────────────────────────────────────

def process_batch(folder_path: str) -> list:
    """
    Processes all supported documents in a folder.
    Cross-document conflict detection runs automatically.
    """
    supported = {".pdf", ".docx", ".txt", ".pptx", ".xlsx"}
    folder    = Path(folder_path)

    if not folder.exists():
        print(f"ERROR: Folder not found: {folder_path}")
        sys.exit(1)

    files = [str(p) for p in sorted(folder.iterdir()) if p.suffix.lower() in supported]

    if not files:
        print(f"ERROR: No supported documents found in {folder_path}")
        print(f"Supported formats: {supported}")
        sys.exit(1)

    print(f"\nFound {len(files)} document(s) to process:")
    for f in files:
        print(f"  - {Path(f).name}")

    # Clear document store for fresh batch
    tools_module.DOCUMENT_STORE.clear()

    results = []
    for file_path in files:
        result = process_document(file_path)
        results.append(result)

    return results


# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────

if __name__ == "__main__":
    print("\n" + "="*60)
    print("  LEGAL DOCUMENT ANALYSIS AGENT")
    print("  Indian Law Context | Groq + LangGraph")
    print("="*60)

    if len(sys.argv) < 2:
        print("Usage: python main.py <folder_path>")
        print("Example: python main.py ./my_documents")
        sys.exit(1)

    # Run batch
    results = process_batch(sys.argv[1])

    # Print results to terminal
    print("\n\n" + "="*60)
    print("  FINAL RESULTS")
    print("="*60)

    for result in results:
        print(f"\n--- {result['file']} ---")
        if result["status"] == "ERROR":
            print(f"ERROR: {result.get('error')}")
        else:
            print(result["agent_output"])

    # Save to JSON
    output_path = "results.json"
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print(f"\n{'='*60}")
    print(f"  Results saved to: {output_path}")
    print(f"  Documents processed: {len(results)}")
    print(f"  Successful: {sum(1 for r in results if r['status'] == 'SUCCESS')}")
    print(f"{'='*60}\n")