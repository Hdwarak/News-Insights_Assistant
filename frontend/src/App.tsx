import React, { useState, useEffect } from 'react';
import './App.css';
import { newsApi, Article } from './api';
import ArticleCard from './components/ArticleCard';
import ChatWidget from './components/ChatWidget';
import Dashboard from './components/Dashboard';

type View = 'news' | 'dashboard';

const App: React.FC = () => {
  const [view, setView] = useState<View>('news');
  const [articles, setArticles] = useState<Article[]>([]);
  const [selectedArticle, setSelectedArticle] = useState<Article | null>(null);
  const [selectedCategory, setSelectedCategory] = useState<string>('all');
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [showChat, setShowChat] = useState(false);
  const [chatUsed, setChatUsed] = useState(false);

  const categories = [
    { id: 'all', name: 'All News' },
    { id: 'tech', name: 'Technology' },
    { id: 'business', name: 'Business' },
    { id: 'world', name: 'World' },
    { id: 'sports', name: 'Sports' },
    { id: 'health', name: 'Health' },
    { id: 'science', name: 'Science' },
    { id: 'entertainment', name: 'Entertainment' },
  ];

  useEffect(() => {
    if (view === 'news') {
      fetchArticles();
    }
  }, [selectedCategory, view]);

  const fetchArticles = async () => {
    try {
      setLoading(true);
      setError(null);
      const category = selectedCategory === 'all' ? undefined : selectedCategory;
      const data = await newsApi.getArticles(category);
      setArticles(data);
    } catch (err) {
      setError('Failed to load articles. Please try again.');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const handleArticleClick = async (article: Article) => {
    setSelectedArticle(article);
    setShowChat(true);
    setChatUsed(false);

    // Log analytics for article view
    try {
      await newsApi.logAnalytics(
        'default_user',
        article.article_id,
        article.category,
        false
      );
    } catch (err) {
      console.error('Failed to log analytics:', err);
    }
  };

  const handleChatUsed = async () => {
    if (!chatUsed && selectedArticle) {
      setChatUsed(true);
      // Update analytics to mark chat as used
      try {
        await newsApi.logAnalytics(
          'default_user',
          selectedArticle.article_id,
          selectedArticle.category,
          true
        );
      } catch (err) {
        console.error('Failed to update analytics:', err);
      }
    }
  };

  const handleBack = () => {
    setSelectedArticle(null);
    setShowChat(false);
    setChatUsed(false);
  };

  const formatDate = (dateString: string | null) => {
    if (!dateString) return '';
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', {
      weekday: 'long',
      year: 'numeric',
      month: 'long',
      day: 'numeric',
    });
  };

  return (
    <div className="app">
      <header className="header">
        <h1>📰 News Insight Assistant</h1>
        <p>AI-powered news platform with contextual insights</p>
      </header>

      <nav className="nav">
        <button
          className={`nav-button ${view === 'news' ? 'active' : ''}`}
          onClick={() => setView('news')}
        >
          News Feed
        </button>
        <button
          className={`nav-button ${view === 'dashboard' ? 'active' : ''}`}
          onClick={() => setView('dashboard')}
        >
          Dashboard
        </button>
        {view === 'news' && (
          <>
            <div style={{ borderLeft: '1px solid #ddd', margin: '0 0.5rem' }}></div>
            {categories.map((cat) => (
              <button
                key={cat.id}
                className={`nav-button ${selectedCategory === cat.id ? 'active' : ''}`}
                onClick={() => setSelectedCategory(cat.id)}
              >
                {cat.name}
              </button>
            ))}
          </>
        )}
      </nav>

      <main className="main-content">
        {view === 'dashboard' ? (
          <Dashboard />
        ) : selectedArticle ? (
          <div className="article-detail">
            <button className="back-button" onClick={handleBack}>
              ← Back to News
            </button>
            <div className="article-detail-content">
              {selectedArticle.image_url && (
                <img
                  src={selectedArticle.image_url}
                  alt={selectedArticle.title}
                  className="article-detail-image"
                  onError={(e) => {
                    (e.target as HTMLImageElement).style.display = 'none';
                  }}
                />
              )}
              <span className="article-category">{selectedArticle.category}</span>
              <h1 className="article-detail-title">{selectedArticle.title}</h1>
              <div className="article-meta" style={{ marginBottom: '1.5rem' }}>
                <span>
                  <strong>{selectedArticle.source}</strong>
                  {selectedArticle.author && ` • ${selectedArticle.author}`}
                </span>
                <span>{formatDate(selectedArticle.published_date)}</span>
              </div>
              <p className="article-detail-text">{selectedArticle.content}</p>
              {selectedArticle.url && (
                <a
                  href={selectedArticle.url}
                  target="_blank"
                  rel="noopener noreferrer"
                  style={{
                    display: 'inline-block',
                    marginTop: '1.5rem',
                    color: '#1a1a1a',
                    textDecoration: 'underline',
                  }}
                >
                  Read full article →
                </a>
              )}
            </div>
          </div>
        ) : loading ? (
          <div className="loading">Loading articles...</div>
        ) : error ? (
          <div className="error">{error}</div>
        ) : articles.length === 0 ? (
          <div className="loading">No articles found</div>
        ) : (
          <div className="article-grid">
            {articles.map((article) => (
              <ArticleCard
                key={article.id}
                article={article}
                onClick={() => handleArticleClick(article)}
              />
            ))}
          </div>
        )}
      </main>

      {showChat && selectedArticle && (
        <ChatWidget
          articleId={selectedArticle.article_id}
          articleTitle={selectedArticle.title}
          onClose={() => setShowChat(false)}
          onChatUsed={handleChatUsed}
        />
      )}
    </div>
  );
};

export default App;
