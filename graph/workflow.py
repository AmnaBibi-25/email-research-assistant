"""Workflow Graph Builder - Orchestrates multi-agent workflow using LangGraph."""
from langgraph.graph import StateGraph, END
from utils.state import AgentState
from agents.web_search_agent import web_search_agent
from agents.email_writer_agent import email_writer_agent


def build_workflow():
    """
    Builds and compiles the multi-agent workflow graph.
    
    Workflow:
        User Question -> Web Search Agent -> Email Writer Agent -> END
    """
    # Build the graph
    graph_builder = StateGraph(AgentState)

    # Add nodes (agents)
    graph_builder.add_node("web_search", web_search_agent)
    graph_builder.add_node("email_writer", email_writer_agent)

    # Define the flow: web search -> email_writer -> end
    graph_builder.set_entry_point("web_search")

    # Add edges (workflow)
    graph_builder.add_edge("web_search", "email_writer")
    graph_builder.add_edge("email_writer", END)

    # Compile the graph
    return graph_builder.compile()
