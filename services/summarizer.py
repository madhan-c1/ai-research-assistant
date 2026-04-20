import requests
from config import OLLAMA_URL

def summarize(query, docs):
    prompt = f"""
    Answer the query using the sources below.
    Provide a clear answer with references.

    Query: {query}
    Sources: {docs}
    """

    res = requests.post(
        OLLAMA_URL,
        json={"model": "llama3", "prompt": prompt, "stream": False}
    )

    return res.json()["response"]