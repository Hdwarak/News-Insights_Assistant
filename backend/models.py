from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func
from datetime import datetime

Base = declarative_base()


class Article(Base):
    __tablename__ = "articles"

    id = Column(Integer, primary_key=True, index=True)
    article_id = Column(String(255), unique=True, nullable=False, index=True)
    title = Column(Text, nullable=False)
    content = Column(Text, nullable=False)
    description = Column(Text)
    category = Column(String(50), nullable=False, index=True)
    source = Column(String(255))
    author = Column(String(255))
    url = Column(Text)
    image_url = Column(Text)
    published_date = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)


class Analytics(Base):
    __tablename__ = "analytics"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String(255), nullable=False, index=True)
    article_id = Column(String(255), ForeignKey("articles.article_id", ondelete="CASCADE"), nullable=False)
    category = Column(String(50), nullable=False, index=True)
    chat_used = Column(Boolean, default=False)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
