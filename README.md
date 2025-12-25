# News Insight Assistant

A full-stack news platform with an AI-powered chatbot that answers questions about articles in real-time.

## Features

- 📰 Real-time news feed from NewsAPI.org
- 💬 Context-aware AI assistant for article Q&A
- 📊 Analytics dashboard showing reading preferences by category
- 🎯 Category-based news organization (Tech, Business, World, Sports)

## Tech Stack

- **Frontend**: React (TypeScript) + Tailwind CSS
- **Backend**: FastAPI (Python)
- **AI Service**: LangChain (Python) + OpenAI/Anthropic
- **Database**: PostgreSQL
- **Deployment**: Docker + Docker Compose

## Project Structure

```
news-insight-assistant/
├── frontend/          # React TypeScript app
├── backend/           # FastAPI service
├── ai-service/        # LangChain AI assistant
├── docker-compose.yml
└── README.md
```

## Quick Start

### Prerequisites

- Docker & Docker Compose
- NewsAPI.org API key (free tier available)
- OpenAI API key or Anthropic API key

### Setup

1. Clone the repository
2. Create `.env` file in root directory:

```env
# News API
NEWS_API_KEY=your_newsapi_key

# AI Service (choose one)
OPENAI_API_KEY=your_openai_key
# OR
ANTHROPIC_API_KEY=your_anthropic_key

# Database
POSTGRES_USER=newsuser
POSTGRES_PASSWORD=newspass
POSTGRES_DB=newsdb
DATABASE_URL=postgresql://newsuser:newspass@db:5432/newsdb
```

3. Run the application:

```bash
docker-compose up --build
```

4. Access the services:
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Docs: http://localhost:8000/docs

## API Endpoints

- `GET /api/articles` - Fetch all articles
- `GET /api/articles/{id}` - Get single article
- `POST /api/chat` - Ask AI about an article
- `POST /api/analytics/log` - Log reading behavior
- `GET /api/analytics/dashboard` - Get user stats

## Development

### Frontend
```bash
cd frontend
npm install
npm run dev
```

### Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

### AI Service
```bash
cd ai-service
pip install -r requirements.txt
python service.py
```

## License

MIT
