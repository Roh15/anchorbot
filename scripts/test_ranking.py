from dotenv import load_dotenv
from ai.ranking import get_ranked_candidates


def test_get_ranked_candidates():
    """
    Test the ranking function with structured output.
    """
    ranked = get_ranked_candidates(limit=5, pool_size=50)
    
    print(f"Ranked {len(ranked)} candidates:\n")
    
    for i, article in enumerate(ranked, 1):
        print(f"{i}. {article['headline']}")
        print(f"   Reason: {article.get('ranking_reason', 'N/A')}")
        print(f"   Published: {article['published_at'].strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"   URL: {article['url']}\n")
    
    assert len(ranked) > 0, "Should return at least one ranked article"
    assert all("ranking_reason" in a for a in ranked), "All articles should have ranking_reason"
    assert all("headline" in a for a in ranked), "All articles should have headline"
    assert all("embedding" in a for a in ranked), "All articles should have embedding"
    
    print("✓ Ranking test passed!")


if __name__ == "__main__":
    load_dotenv()
    test_get_ranked_candidates()