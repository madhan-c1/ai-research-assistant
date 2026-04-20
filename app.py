from fastapi import FastAPI
from agent.graph import build_graph

app = FastAPI()
graph = build_graph()

@app.get("/ask")
def ask(q: str):
    result = graph.invoke({"query": q})
    return result