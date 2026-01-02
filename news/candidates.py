import ast
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from sqlalchemy import text

from db.session import engine


def get_diverse_candidates(limit: int = 5, pool_size: int = 50):
    """
    Returns diverse unposted articles that are dissimilar to each other.
    
    Uses a greedy selection algorithm to maximize diversity within the result set.
    
    Args:
        limit: Number of diverse articles to return (default 5)
        pool_size: Candidate pool size to consider (default 50)
    
    Returns:
        List of dicts with keys: id, headline, summary, url, published_at
    """
    
    # Fetch recent unposted articles
    query = """
    SELECT id, headline, summary, url, source, published_at, embedding
    FROM news_items
    WHERE posted = FALSE
    ORDER BY published_at DESC
    LIMIT :pool_size
    """
    
    with engine.begin() as conn:
        results = conn.execute(text(query), {"pool_size": pool_size}).fetchall()
    
    if not results:
        return []
    
    # Convert to dicts with embeddings as numpy arrays
    articles = []
    for row in results:
        # Parse embedding from string representation
        if isinstance(row.embedding, str):
            embedding_list = ast.literal_eval(row.embedding)
        else:
            embedding_list = row.embedding
        
        articles.append({
            "id": row.id,
            "headline": row.headline,
            "summary": row.summary,
            "url": row.url,
            "source": row.source,
            "published_at": row.published_at,
            "embedding": np.array(embedding_list, dtype=np.float32),
        })
    
    # Greedy diversity selection
    selected = []
    remaining = list(range(len(articles)))
    
    # Start with most recent article
    selected.append(articles[remaining.pop(0)])
    
    # Greedily pick articles most dissimilar to already-selected ones
    while len(selected) < limit and remaining:
        best_idx = None
        best_min_similarity = -1
        
        for candidate_pos, candidate_idx in enumerate(remaining):
            candidate = articles[candidate_idx]
            
            # Find minimum similarity to all selected articles
            similarities = [
                cosine_similarity(
                    candidate["embedding"].reshape(1, -1),
                    selected_article["embedding"].reshape(1, -1),
                )[0][0]
                for selected_article in selected
            ]
            
            min_similarity = min(similarities)
            
            # Pick article with highest minimum distance
            if min_similarity > best_min_similarity:
                best_min_similarity = min_similarity
                best_idx = candidate_pos
        
        selected.append(articles[remaining.pop(best_idx)])
    
    # Re-sort by published_at (most recent first)
    selected.sort(key=lambda x: x["published_at"], reverse=True)
    
    # Return dicts with embeddings
    return [
        {
            "id": a["id"],
            "headline": a["headline"],
            "summary": a["summary"],
            "url": a["url"],
            "source": a["source"],
            "published_at": a["published_at"],
            "embedding": a["embedding"].tolist(),
        }
        for a in selected
    ]