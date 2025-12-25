import httpx
import os
from datetime import datetime
from typing import List, Dict, Any
import hashlib


class NewsService:
    def __init__(self):
        self.api_key = os.getenv("NEWS_API_KEY")
        self.base_url = "https://newsapi.org/v2"
        
        # Category mapping for NewsAPI
        self.categories = {
            "tech": "technology",
            "business": "business",
            "world": "general",
            "sports": "sports",
            "health": "health",
            "science": "science",
            "entertainment": "entertainment"
        }
    
    async def fetch_articles(self, category: str = "general", page: int = 1, page_size: int = 20) -> List[Dict[str, Any]]:
        """Fetch articles from NewsAPI"""
        if not self.api_key:
            raise ValueError("NEWS_API_KEY not set in environment variables")
        
        # Map frontend category to NewsAPI category
        newsapi_category = self.categories.get(category.lower(), "general")
        
        url = f"{self.base_url}/top-headlines"
        params = {
            "apiKey": self.api_key,
            "category": newsapi_category,
            "language": "en",
            "page": page,
            "pageSize": page_size
        }
        
        async with httpx.AsyncClient() as client:
            response = await client.get(url, params=params)
            response.raise_for_status()
            data = response.json()
            
            articles = []
            for item in data.get("articles", []):
                # Generate unique article ID from URL
                article_id = self._generate_article_id(item.get("url", ""))
                
                articles.append({
                    "article_id": article_id,
                    "title": item.get("title", ""),
                    "content": item.get("content") or item.get("description", ""),
                    "description": item.get("description", ""),
                    "category": category,
                    "source": item.get("source", {}).get("name", ""),
                    "author": item.get("author", ""),
                    "url": item.get("url", ""),
                    "image_url": item.get("urlToImage", ""),
                    "published_date": self._parse_date(item.get("publishedAt"))
                })
            
            return articles
    
    def _generate_article_id(self, url: str) -> str:
        """Generate unique article ID from URL"""
        return hashlib.md5(url.encode()).hexdigest()
    
    def _parse_date(self, date_str: str) -> datetime:
        """Parse ISO date string to datetime"""
        if not date_str:
            return datetime.utcnow()
        try:
            return datetime.fromisoformat(date_str.replace('Z', '+00:00'))
        except:
            return datetime.utcnow()
