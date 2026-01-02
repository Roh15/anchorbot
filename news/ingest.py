from typing import List
from news.schema import NewsItem
from news.gnews import fetch_gnews
from news.newsapi import fetch_newsapi


def ingest_news(limit_per_source: int = 10) -> List[NewsItem]:
    items: List[NewsItem] = []

    try:
        items.extend(fetch_gnews(max_results=limit_per_source))
    except Exception as e:
        print(f"GNews failed: {e}")

    try:
        items.extend(fetch_newsapi(page_size=limit_per_source))
    except Exception as e:
        print(f"NewsAPI failed: {e}")

    return items
