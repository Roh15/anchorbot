from news.candidates import get_diverse_candidates


def test_get_diverse_candidates():
    """
    Test the diverse candidates function.
    """
    candidates = get_diverse_candidates(limit=5, pool_size=50)
    
    print(f"Found {len(candidates)} diverse candidates:\n")
    
    for i, article in enumerate(candidates, 1):
        print(f"{i}. {article['published_at'].strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"   ID: {article['id']}")
        print(f"   Headline: {article['headline']}")
        print(f"   Embedding dim: {len(article['embedding'])}")
        print(f"   URL: {article['url']}\n")
    
    assert len(candidates) <= 5, "Should return at most 5 articles"
    assert all("id" in a for a in candidates), "All articles should have id"
    assert all("headline" in a for a in candidates), "All articles should have headline"
    assert all("embedding" in a for a in candidates), "All articles should have embedding"
    assert all(len(a["embedding"]) == 384 for a in candidates), "Embeddings should be 384-dimensional"
    
    print("✓ All tests passed!")


if __name__ == "__main__":
    test_get_diverse_candidates()