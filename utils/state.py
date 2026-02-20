"""State management for the Email Research Assistant. Defines the shared state structure passed between agents."""
from typing import TypedDict, Annotated
import operator


class AgentState(TypedDict):
    """Shared state passed between all agents in the workflow."""
    question: str
    web_search_results: str
    email_draft: str
    messages: Annotated[list, operator.add]