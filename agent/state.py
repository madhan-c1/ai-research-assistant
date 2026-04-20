from typing import TypedDict, List

class AgentState(TypedDict):
    query: str
    search_results: List
    answer: str
    citations: List