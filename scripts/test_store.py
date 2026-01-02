from dotenv import load_dotenv
from news.ingest import ingest_news
from news.store import store_news_items

def main():
    load_dotenv()

    items = ingest_news(limit_per_source=5)
    inserted = store_news_items(items)

    print(f"Ingested {len(items)} items")
    print(f"Inserted {inserted} new rows into PostgreSQL")

if __name__ == "__main__":
    main()
