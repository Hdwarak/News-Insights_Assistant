import React, { useState, useEffect } from 'react';
import { newsApi, DashboardData } from '../api';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';

const Dashboard: React.FC = () => {
  const [data, setData] = useState<DashboardData | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetchDashboard();
  }, []);

  const fetchDashboard = async () => {
    try {
      setLoading(true);
      const dashboardData = await newsApi.getDashboard();
      setData(dashboardData);
      setError(null);
    } catch (err) {
      setError('Failed to load dashboard data');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return <div className="loading">Loading dashboard...</div>;
  }

  if (error) {
    return <div className="error">{error}</div>;
  }

  if (!data) {
    return <div className="error">No data available</div>;
  }

  const chartData = data.category_stats.map((stat) => ({
    category: stat.category,
    'Articles Read': stat.count,
    'Chat Usage %': Math.round(stat.chat_usage_rate * 100),
  }));

  return (
    <div className="dashboard">
      <h2>Your Reading Analytics</h2>

      <div className="stats-grid">
        <div className="stat-card">
          <div className="stat-value">{data.total_articles_read}</div>
          <div className="stat-label">Total Articles Read</div>
        </div>
        <div className="stat-card">
          <div className="stat-value">{data.category_stats.length}</div>
          <div className="stat-label">Categories Explored</div>
        </div>
        <div className="stat-card">
          <div className="stat-value">{data.most_read_category || 'N/A'}</div>
          <div className="stat-label">Favorite Category</div>
        </div>
      </div>

      {chartData.length > 0 && (
        <>
          <h3 style={{ marginBottom: '1rem', fontSize: '1.3rem' }}>
            Reading by Category
          </h3>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={chartData}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="category" />
              <YAxis />
              <Tooltip />
              <Legend />
              <Bar dataKey="Articles Read" fill="#1a1a1a" />
              <Bar dataKey="Chat Usage %" fill="#666" />
            </BarChart>
          </ResponsiveContainer>
        </>
      )}
    </div>
  );
};

export default Dashboard;
