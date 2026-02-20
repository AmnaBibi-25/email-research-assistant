"""Web Search Agent - Searches the web for information."""
from langchain_community.tools import DuckDuckGoSearchRun
from utils.state import AgentState

# Tool: DuckDuckGo search
web_search_tool = DuckDuckGoSearchRun()

def web_search_agent(state: AgentState) -> AgentState:
    """Searches web using DuckDuckGo and updates state with results."""
    question = state["question"]
    print(f"\n[Web Search Agent] Searching for: {question}")
    results = web_search_tool.run(question)
    state["web_search_results"] = results
    state["messages"].append(f"Web Search Agent: Found information about {question}")
    return state
