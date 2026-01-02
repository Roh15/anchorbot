from sqlalchemy import text
from db.session import engine
from news.schema import NewsItem
from news.embeddings import get_embedding

INSERT_SQL = """
INSERT INTO news_items (
    source, headline, summary, url, published_at, embedding
)
VALUES (
    :source, :headline, :summary, :url, :published_at, CAST(:embedding AS vector)
)
ON CONFLICT (url) DO NOTHING;
"""

def store_news_items(items: list[NewsItem]) -> int:
    inserted_count = 0
    with engine.begin() as conn:
        for item in items:
            emb = get_embedding(item.headline)

            params = item.model_dump()
            params["embedding"] = emb

            res = conn.execute(text(INSERT_SQL), params)
            inserted_count += res.rowcount

    return inserted_count
