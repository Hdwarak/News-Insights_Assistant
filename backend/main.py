from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List, Optional
import httpx
import os

from database import get_db, engine
from models import Base, Article as ArticleModel, Analytics as AnalyticsModel
from schemas import (
    Article, ArticleCreate, ChatRequest, ChatResponse,
    AnalyticsLog, AnalyticsLogResponse, DashboardResponse, CategoryStats
)
from news_service import NewsService

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="News Insight Assistant API", version="1.0.0")

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://frontend:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

news_service = NewsService()
AI_SERVICE_URL = os.getenv("AI_SERVICE_URL", "http://localhost:8001")


@app.get("/")
async def root():
    return {"message": "News Insight Assistant API", "version": "1.0.0"}


@app.get("/api/articles", response_model=List[Article])
async def get_articles(
    category: Optional[str] = Query(None, description="Filter by category"),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Get all articles, optionally filtered by category"""
    # First, try to fetch fresh articles from NewsAPI
    try:
        if category:
            fresh_articles = await news_service.fetch_articles(category=category, page_size=limit)
        else:
            # Fetch from multiple categories if no specific category requested
            fresh_articles = []
            for cat in ["tech", "business", "world", "sports"]:
                articles = await news_service.fetch_articles(category=cat, page_size=5)
                fresh_articles.extend(articles)
        
        # Store new articles in database
        for article_data in fresh_articles:
            existing = db.query(ArticleModel).filter(
                ArticleModel.article_id == article_data["article_id"]
            ).first()
            
            if not existing:
                db_article = ArticleModel(**article_data)
                db.add(db_article)
        
        db.commit()
    except Exception as e:
        print(f"Error fetching fresh articles: {e}")
    
    # Query from database
    query = db.query(ArticleModel)
    if category:
        query = query.filter(ArticleModel.category == category)
    
    articles = query.order_by(ArticleModel.published_date.desc()).offset(skip).limit(limit).all()
    return articles


@app.get("/api/articles/{article_id}", response_model=Article)
async def get_article(article_id: str, db: Session = Depends(get_db)):
    """Get a single article by ID"""
    article = db.query(ArticleModel).filter(ArticleModel.article_id == article_id).first()
    if not article:
        raise HTTPException(status_code=404, detail="Article not found")
    return article


@app.post("/api/chat", response_model=ChatResponse)
async def chat_with_article(chat_request: ChatRequest, db: Session = Depends(get_db)):
    """Ask a question about an article using AI assistant"""
    # Get article from database
    article = db.query(ArticleModel).filter(
        ArticleModel.article_id == chat_request.article_id
    ).first()
    
    if not article:
        raise HTTPException(status_code=404, detail="Article not found")
    
    # Call AI service
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{AI_SERVICE_URL}/ask",
                json={
                    "article_title": article.title,
                    "article_content": article.content,
                    "question": chat_request.question
                },
                timeout=30.0
            )
            response.raise_for_status()
            ai_response = response.json()
        
        return ChatResponse(
            answer=ai_response["answer"],
            article_title=article.title
        )
    
    except httpx.HTTPError as e:
        raise HTTPException(status_code=500, detail=f"AI service error: {str(e)}")


@app.post("/api/analytics/log", response_model=AnalyticsLogResponse)
async def log_analytics(log: AnalyticsLog, db: Session = Depends(get_db)):
    """Log user reading behavior"""
    db_log = AnalyticsModel(**log.dict())
    db.add(db_log)
    db.commit()
    db.refresh(db_log)
    return db_log


@app.get("/api/analytics/dashboard", response_model=DashboardResponse)
async def get_dashboard(
    user_id: str = Query("default_user"),
    db: Session = Depends(get_db)
):
    """Get analytics dashboard for a user"""
    # Get total articles read
    total_articles = db.query(AnalyticsModel).filter(
        AnalyticsModel.user_id == user_id
    ).count()
    
    # Get category statistics
    category_data = db.query(
        AnalyticsModel.category,
        func.count(AnalyticsModel.id).label("count"),
        func.avg(func.cast(AnalyticsModel.chat_used, type_=Integer)).label("chat_rate")
    ).filter(
        AnalyticsModel.user_id == user_id
    ).group_by(
        AnalyticsModel.category
    ).all()
    
    category_stats = [
        CategoryStats(
            category=cat,
            count=count,
            chat_usage_rate=float(chat_rate or 0)
        )
        for cat, count, chat_rate in category_data
    ]
    
    # Sort by count to find most read category
    category_stats.sort(key=lambda x: x.count, reverse=True)
    most_read = category_stats[0].category if category_stats else None
    
    return DashboardResponse(
        user_id=user_id,
        total_articles_read=total_articles,
        category_stats=category_stats,
        most_read_category=most_read
    )


@app.get("/api/categories")
async def get_categories():
    """Get available news categories"""
    return {
        "categories": [
            {"id": "tech", "name": "Technology"},
            {"id": "business", "name": "Business"},
            {"id": "world", "name": "World"},
            {"id": "sports", "name": "Sports"},
            {"id": "health", "name": "Health"},
            {"id": "science", "name": "Science"},
            {"id": "entertainment", "name": "Entertainment"}
        ]
    }


# Import Integer for SQLAlchemy cast
from sqlalchemy import Integer


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
