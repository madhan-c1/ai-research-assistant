from langgraph.graph import StateGraph
from agent.state import AgentState
from agent.nodes import search_node, summarize_node, citation_node

def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("search", search_node)
    graph.add_node("summarize", summarize_node)
    graph.add_node("citations", citation_node)

    graph.set_entry_point("search")

    graph.add_edge("search", "summarize")
    graph.add_edge("summarize", "citations")

    return graph.compile()