
from tavily import TavilyClient
from app.config import settings


def search_prospects(query: str, max_results: int = 10) -> list:
    if not settings.tavily_api_key:
        raise ValueError("Tavily API key not found in .env")

    client = TavilyClient(
        api_key=settings.tavily_api_key
    )

    response = client.search(
        query=query,
        search_depth="basic",
        max_results=max_results,
        include_answer=False
    )

    return response.get("results", [])
