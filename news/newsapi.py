import os
import requests
from datetime import datetime
from typing import List
from news.schema import NewsItem


NEWSAPI_ENDPOINT = "https://newsapi.org/v2/top-headlines"


def fetch_newsapi(
    language: str = "en",
    page_size: int = 10,
) -> List[NewsItem]:
    api_key = os.getenv("NEWSAPI_KEY")
    if not api_key:
        raise RuntimeError("NEWSAPI_KEY not set")

    params = {
        "apiKey": api_key,
        "language": language,
        "pageSize": page_size,
    }

    response = requests.get(NEWSAPI_ENDPOINT, params=params, timeout=10)
    response.raise_for_status()

    data = response.json()

    items = []
    for article in data.get("articles", []):
        if not article.get("title") or not article.get("url"):
            continue

        items.append(
            NewsItem(
                source=article["source"]["name"],
                headline=article["title"],
                summary=article.get("description"),
                url=article["url"],
                published_at=datetime.fromisoformat(
                    article["publishedAt"].replace("Z", "+00:00")
                ),
                topic=None,
            )
        )

    return items
