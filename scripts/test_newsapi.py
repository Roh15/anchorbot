from dotenv import load_dotenv
from news.newsapi import fetch_newsapi


def main():
    load_dotenv()

    items = fetch_newsapi(page_size=5)

    print(f"Fetched {len(items)} NewsAPI articles\n")

    for i, item in enumerate(items, start=1):
        print("=" * 80)
        print(f"[{i}] {item.headline}")
        print(f"Source: {item.source}")
        print(f"Published: {item.published_at}")
        print(f"URL: {item.url}")
        if item.summary:
            print(f"Summary: {item.summary}")


if __name__ == "__main__":
    main()
