from services.search import search_web
from services.summarizer import summarize
from services.citation import format_citations
from utils.logger import log

def search_node(state):
    results = search_web(state["query"])
    log("search_done", results)
    return {"search_results": results}

def summarize_node(state):
    answer = summarize(state["query"], state["search_results"])
    log("summary_done", answer)
    return {"answer": answer}

def citation_node(state):
    citations = format_citations(state["search_results"])
    return {"citations": citations}