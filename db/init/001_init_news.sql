-- Enable vector extension
CREATE EXTENSION IF NOT EXISTS vector;

-- News ingestion table
CREATE TABLE IF NOT EXISTS news_items (
    id SERIAL PRIMARY KEY,
    source TEXT NOT NULL,
    headline TEXT NOT NULL,
    summary TEXT,
    url TEXT UNIQUE NOT NULL,
    published_at TIMESTAMPTZ NOT NULL,
    embedding VECTOR(384),
    ingested_at TIMESTAMPTZ DEFAULT NOW(),
    posted BOOLEAN DEFAULT FALSE,
);

-- Standard indexes
CREATE INDEX IF NOT EXISTS idx_news_published_at
    ON news_items (published_at DESC);

CREATE INDEX IF NOT EXISTS idx_news_posted
    ON news_items (posted);

-- Vector similarity index
CREATE INDEX IF NOT EXISTS idx_news_embedding
    ON news_items
    USING ivfflat (embedding vector_cosine_ops)
    WITH (lists = 100);
