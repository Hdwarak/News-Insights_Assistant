from pydantic import BaseModel, HttpUrl
from typing import Optional
from datetime import datetime


class ArticleBase(BaseModel):
    title: str
    content: str
    description: Optional[str] = None
    category: str
    source: Optional[str] = None
    author: Optional[str] = None
    url: Optional[str] = None
    image_url: Optional[str] = None
    published_date: Optional[datetime] = None


class ArticleCreate(ArticleBase):
    article_id: str


class Article(ArticleBase):
    id: int
    article_id: str
    created_at: datetime

    class Config:
        from_attributes = True


class ChatRequest(BaseModel):
    article_id: str
    question: str
    user_id: str = "default_user"


class ChatResponse(BaseModel):
    answer: str
    article_title: str


class AnalyticsLog(BaseModel):
    user_id: str
    article_id: str
    category: str
    chat_used: bool = False


class AnalyticsLogResponse(BaseModel):
    id: int
    user_id: str
    article_id: str
    category: str
    chat_used: bool
    timestamp: datetime

    class Config:
        from_attributes = True


class CategoryStats(BaseModel):
    category: str
    count: int
    chat_usage_rate: float


class DashboardResponse(BaseModel):
    user_id: str
    total_articles_read: int
    category_stats: list[CategoryStats]
    most_read_category: Optional[str] = None
