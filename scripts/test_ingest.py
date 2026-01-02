from dotenv import load_dotenv
from news.ingest import ingest_news

load_dotenv()

items = ingest_news(limit_per_source=5)

for item in items:
    print("=" * 80)
    print(item.headline)
    print(item.source)
    print(item.published_at)
    print(item.url)
