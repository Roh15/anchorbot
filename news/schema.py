from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class NewsItem(BaseModel):
    source: str
    headline: str
    summary: Optional[str]
    url: str
    published_at: datetime
