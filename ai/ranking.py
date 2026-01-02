"""
news/ranking.py

Ranks news articles by meme potential using Gemini with structured output.
"""

from pydantic import BaseModel, Field
from typing import List
from news.candidates import get_diverse_candidates
from ai.gemini import get_gemini_client, MODEL_NAME


class RankedArticle(BaseModel):
    rank: int = Field(description="Ranking position")
    headline: str = Field(description="Article headline")
    reason: str = Field(description="Brief explanation of ranking")


class RankingResponse(BaseModel):
    ranked_articles: List[RankedArticle] = Field(description="Articles ranked by meme potential")


def get_ranked_candidates(limit: int = 5, pool_size: int = 50):
    """
    Gets diverse candidates and ranks them by meme potential.
    
    Ranking considers:
    - Engagement value: How likely to get interactions
    - Memeability: How well suited for meme format
    - Humor potential: Funny angle or absurdist appeal
    
    Args:
        limit: Number of candidates to return (default 5)
        pool_size: Candidate pool size (default 50)
    
    Returns:
        List of ranked articles with ranking_reason
    """
    
    # Get diverse candidates
    candidates = get_diverse_candidates(limit=limit, pool_size=pool_size)
    
    if not candidates:
        return []
    
    # Format articles for Gemini
    articles_text = "\n\n".join([
        f"Article {i + 1}:\nHeadline: {article['headline']}\nSummary: {article['summary']}"
        for i, article in enumerate(candidates)
    ])
    
    # Prompt Gemini to rank
    prompt = f"""You are a social media strategist for a meme news account. The goal is to post news that:
1. Keeps audiences engaged with current events
2. Has strong meme-ability and visual/conceptual potential
3. Contains humor, absurdist angles, or ironic commentary
4. Makes serious topics accessible and entertaining

Rank these news articles from most to least relevant for a meme news account. Consider the blend of:
- How engaging/viral-worthy the topic is
- How easy it is to create memes (visual potential, absurdist elements, ironic angles)
- The inherent humor or entertainment value

Here are the candidates:

{articles_text}

Return a ranking of all articles with brief explanations."""
    
    client = get_gemini_client()
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_json_schema": RankingResponse.model_json_schema(),
        },
    )
    
    # Parse structured response
    try:
        ranking_response = RankingResponse.model_validate_json(response.text)
        ranking_data = ranking_response.ranked_articles
    except Exception as e:
        print(f"Error parsing ranking response: {e}")
        return [
            {**article, "ranking_reason": "Could not rank with Gemini"}
            for article in candidates
        ]
    
    # Map rankings back to full article data
    ranked_articles = []
    headline_to_article = {article["headline"]: article for article in candidates}
    
    for rank_item in ranking_data:
        if rank_item.headline in headline_to_article:
            article = headline_to_article[rank_item.headline]
            article["ranking_reason"] = rank_item.reason
            ranked_articles.append(article)
    
    return ranked_articles
