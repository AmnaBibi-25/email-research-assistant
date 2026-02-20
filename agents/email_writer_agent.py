"""Email Writer Agent - Drafts professional emails based on research."""
from langchain_groq import ChatGroq
from utils.state import AgentState
import os
from dotenv import load_dotenv
load_dotenv()


# Initialize LLM
groq_api_key = os.getenv("GROQ_API_KEY")
groq_model = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
sender_name = os.getenv("SENDER_NAME", "[Your Name]")
recipient_name = os.getenv("RECIPIENT_NAME", "[User]")
llm = ChatGroq(api_key=groq_api_key, model=groq_model)


def email_writer_agent(state: AgentState) -> AgentState:
    """Drafts email using Groq LLM based on web search summary."""
    print(f"\n[Email Writer Agent] Drafting email...")
    prompt = f"""
You are an expert email writer.
User asked: "{state['question']}"
Web search summary: "{state['web_search_results']}"

Draft a professional, concise email response based on this information.
Format:
Subject: [write a relevant subject line]

Dear {recipient_name},

[Write 2-3 professional paragraphs with the researched information]

Best regards,
{sender_name}
"""
    response = llm.invoke(prompt)
    state["email_draft"] = response.content
    state["messages"].append("Email Writer: Completed draft")
    return state