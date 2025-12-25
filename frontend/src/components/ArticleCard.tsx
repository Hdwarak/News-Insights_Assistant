import React from 'react';
import { Article } from '../api';

interface ArticleCardProps {
  article: Article;
  onClick: () => void;
}

const ArticleCard: React.FC<ArticleCardProps> = ({ article, onClick }) => {
  const formatDate = (dateString: string | null) => {
    if (!dateString) return '';
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', {
      month: 'short',
      day: 'numeric',
      year: 'numeric',
    });
  };

  return (
    <div className="article-card" onClick={onClick}>
      {article.image_url && (
        <img
          src={article.image_url}
          alt={article.title}
          className="article-image"
          onError={(e) => {
            (e.target as HTMLImageElement).style.display = 'none';
          }}
        />
      )}
      <div className="article-content">
        <span className="article-category">{article.category}</span>
        <h3 className="article-title">{article.title}</h3>
        {article.description && (
          <p className="article-description">
            {article.description.substring(0, 150)}
            {article.description.length > 150 ? '...' : ''}
          </p>
        )}
        <div className="article-meta">
          <span>{article.source}</span>
          <span>{formatDate(article.published_date)}</span>
        </div>
      </div>
    </div>
  );
};

export default ArticleCard;
