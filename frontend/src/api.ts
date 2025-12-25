import axios from 'axios';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

export interface Article {
  id: number;
  article_id: string;
  title: string;
  content: string;
  description: string | null;
  category: string;
  source: string | null;
  author: string | null;
  url: string | null;
  image_url: string | null;
  published_date: string | null;
  created_at: string;
}

export interface ChatMessage {
  role: 'user' | 'assistant';
  content: string;
}

export interface CategoryStats {
  category: string;
  count: number;
  chat_usage_rate: number;
}

export interface DashboardData {
  user_id: string;
  total_articles_read: number;
  category_stats: CategoryStats[];
  most_read_category: string | null;
}

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const newsApi = {
  // Fetch articles
  getArticles: async (category?: string): Promise<Article[]> => {
    const params = category ? { category } : {};
    const response = await api.get('/api/articles', { params });
    return response.data;
  },

  // Get single article
  getArticle: async (articleId: string): Promise<Article> => {
    const response = await api.get(`/api/articles/${articleId}`);
    return response.data;
  },

  // Ask AI about article
  askQuestion: async (
    articleId: string,
    question: string,
    userId: string = 'default_user'
  ): Promise<{ answer: string; article_title: string }> => {
    const response = await api.post('/api/chat', {
      article_id: articleId,
      question,
      user_id: userId,
    });
    return response.data;
  },

  // Log analytics
  logAnalytics: async (
    userId: string,
    articleId: string,
    category: string,
    chatUsed: boolean = false
  ): Promise<void> => {
    await api.post('/api/analytics/log', {
      user_id: userId,
      article_id: articleId,
      category,
      chat_used: chatUsed,
    });
  },

  // Get dashboard
  getDashboard: async (userId: string = 'default_user'): Promise<DashboardData> => {
    const response = await api.get('/api/analytics/dashboard', {
      params: { user_id: userId },
    });
    return response.data;
  },

  // Get categories
  getCategories: async (): Promise<Array<{ id: string; name: string }>> => {
    const response = await api.get('/api/categories');
    return response.data.categories;
  },
};
