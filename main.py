"""Email Research Assistant - A multi-agent system that researches topics and drafts professional emails."""
import os
from dotenv import load_dotenv
from graph.workflow import build_workflow

load_dotenv()
output_filename = os.getenv("OUTPUT_FILENAME", "email_draft.txt")


def save_output(result: dict, filename: str) -> None:
    """Saves workflow results to a text file"""
    with open(output_filename, "w", encoding="utf-8") as f:
        f.write("="*60 + "\n")
        f.write("EMAIL RESEARCH ASSISTANT OUTPUT\n")
        f.write("="*60 + "\n\n")
        
        f.write(f"Question: {result['question']}\n\n")
        
        f.write("="*60 + "\n")
        f.write("WEB SEARCH FINDINGS\n")
        f.write("="*60 + "\n")
        f.write(result['web_search_results'] + "\n\n")
        
        f.write("="*60 + "\n")
        f.write("EMAIL DRAFT\n")
        f.write("="*60 + "\n")
        f.write(result['email_draft'] + "\n\n")
        
        f.write("="*60 + "\n")
        f.write("WORKFLOW LOG\n")
        f.write("="*60 + "\n")
        for msg in result["messages"]:
            f.write(f"- {msg}\n")

def main():
    user_question = "What are the latest advancements in Multi-agent AI systems?"
    
    print("EMAIL RESEARCH ASSISTANT")
    print(f"\nQuestion: {user_question}\n")
    
    # Build and compile workflow
    app = build_workflow()
    
    # Initialize state
    initial_state = {
        "question": user_question,
        "web_search_results": "",
        "email_draft": "",
        "messages": []
    }
    
    print("Starting workflow...")
    result = app.invoke(initial_state)
    
    print("\n--- Draft Email ---\n")
    print(result["email_draft"])
    
    save_output(result, output_filename)
    print(f"\nOutput saved to: {output_filename}")     

if __name__ == "__main__":
    main()
