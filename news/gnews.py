import os
import requests
from datetime import datetime
from typing import List
from news.schema import NewsItem


GNEWS_ENDPOINT = "https://gnews.io/api/v4/top-headlines"


def fetch_gnews(
    language: str = "en",
    max_results: int = 10,
) -> List[NewsItem]:
    api_key = os.getenv("GNEWS_API_KEY")
    if not api_key:
        raise RuntimeError("GNEWS_API_KEY not set")

    params = {
        "token": api_key,
        "lang": language,
        "max": max_results,
    }

    response = requests.get(GNEWS_ENDPOINT, params=params, timeout=10)
    response.raise_for_status()

    data = response.json()

    items = []
    for article in data.get("articles", []):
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
