import requests
from config import TAVILY_API_KEY

def search_web(query: str):
    url = "https://api.tavily.com/search"

    res = requests.post(
        url,
        json={
            "api_key": TAVILY_API_KEY,
            "query": query,
            "max_results": 5
        }
    )

    data = res.json()

    return data.get("results", [])