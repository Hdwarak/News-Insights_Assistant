# News Insight Assistant - File Structure

## Directory Tree

```
news-insight-assistant/
├── README.md                    # Main project documentation
├── SETUP.md                     # Detailed setup instructions
├── ARCHITECTURE.md              # System architecture documentation
├── PROJECT_SUMMARY.md           # Portfolio/resume project summary
├── docker-compose.yml           # Multi-service orchestration
├── .env.example                 # Environment variables template
├── .gitignore                   # Git ignore patterns
├── start.sh                     # Quick start script
│
├── backend/                     # FastAPI backend service
│   ├── Dockerfile              # Backend container definition
│   ├── requirements.txt        # Python dependencies
│   ├── init.sql               # Database initialization
│   ├── main.py                # Application entry point
│   ├── models.py              # SQLAlchemy database models
│   ├── schemas.py             # Pydantic validation schemas
│   ├── database.py            # Database connection setup
│   └── news_service.py        # NewsAPI integration
│
├── ai-service/                  # LangChain AI service
│   ├── Dockerfile              # AI service container definition
│   ├── requirements.txt        # Python dependencies
│   ├── service.py             # FastAPI service for AI
│   └── assistant.py           # LangChain AI logic
│
└── frontend/                    # React frontend application
    ├── Dockerfile              # Frontend container definition
    ├── package.json           # NPM dependencies
    ├── tsconfig.json          # TypeScript configuration
    ├── public/
    │   └── index.html         # HTML template
    └── src/
        ├── index.tsx          # Application entry point
        ├── index.css          # Global styles
        ├── App.tsx            # Main application component
        ├── App.css            # Application styles
        ├── api.ts             # Backend API client
        └── components/
            ├── ArticleCard.tsx    # Article preview component
            ├── ChatWidget.tsx     # AI chat interface
            └── Dashboard.tsx      # Analytics dashboard
```

## File Descriptions

### Root Level

| File | Purpose |
|------|---------|
| `README.md` | Project overview, features, quick start guide |
| `SETUP.md` | Comprehensive setup and deployment instructions |
| `ARCHITECTURE.md` | System architecture, design decisions, data flow |
| `PROJECT_SUMMARY.md` | Portfolio-ready project summary |
| `docker-compose.yml` | Orchestrates all services (db, backend, ai, frontend) |
| `.env.example` | Template for environment variables |
| `.gitignore` | Files to exclude from version control |
| `start.sh` | Automated setup and startup script |

### Backend Service (`backend/`)

| File | Lines | Purpose |
|------|-------|---------|
| `Dockerfile` | 15 | Container build instructions |
| `requirements.txt` | 9 | FastAPI, SQLAlchemy, psycopg2, httpx |
| `init.sql` | 30 | Database schema and indexes |
| `main.py` | 200+ | API endpoints, business logic |
| `models.py` | 40 | Article and Analytics ORM models |
| `schemas.py` | 70 | Request/response validation |
| `database.py` | 20 | Database connection management |
| `news_service.py` | 90 | NewsAPI.org integration |

**Key Features:**
- Async API endpoints
- PostgreSQL integration
- NewsAPI fetching
- AI service communication
- Analytics aggregation

### AI Service (`ai-service/`)

| File | Lines | Purpose |
|------|-------|---------|
| `Dockerfile` | 15 | Container build instructions |
| `requirements.txt` | 7 | LangChain, Anthropic, OpenAI |
| `service.py` | 70 | FastAPI service endpoints |
| `assistant.py` | 90 | LangChain AI logic and prompting |

**Key Features:**
- LangChain integration
- Claude/GPT support
- Context-aware prompting
- Async processing

### Frontend Application (`frontend/`)

| File | Lines | Purpose |
|------|-------|---------|
| `Dockerfile` | 15 | Container build instructions |
| `package.json` | 40 | React, TypeScript, Recharts, Axios |
| `tsconfig.json` | 20 | TypeScript compiler config |
| `public/index.html` | 20 | HTML template |
| `src/index.tsx` | 15 | React root renderer |
| `src/index.css` | 15 | Base styles |
| `src/App.tsx` | 250+ | Main application logic |
| `src/App.css` | 400+ | Complete styling |
| `src/api.ts` | 100 | Backend API client |
| `src/components/ArticleCard.tsx` | 50 | Article preview card |
| `src/components/ChatWidget.tsx` | 100 | AI chat interface |
| `src/components/Dashboard.tsx` | 100 | Analytics visualization |

**Key Features:**
- TypeScript for type safety
- Responsive design
- Real-time chat interface
- Data visualization with Recharts
- Clean, modern UI

## Total Statistics

- **Total Files**: 25+
- **Total Lines of Code**: ~2,000+
- **Languages**: TypeScript, Python, SQL, Bash
- **Frameworks**: React, FastAPI, LangChain
- **Services**: 4 (Frontend, Backend, AI, Database)
- **API Endpoints**: 7
- **Components**: 3 React components
- **Database Tables**: 2

## Technology Breakdown

### Frontend (40%)
- React + TypeScript
- Modern CSS3
- Axios HTTP client
- Recharts visualization

### Backend (35%)
- FastAPI (Python)
- SQLAlchemy ORM
- Pydantic validation
- PostgreSQL integration

### AI Service (15%)
- LangChain framework
- Anthropic Claude / OpenAI
- Prompt engineering
- Context management

### DevOps (10%)
- Docker containerization
- Docker Compose orchestration
- Environment configuration
- Deployment scripts

## Quick Reference

### Adding a New Feature

1. **Backend API**: Add endpoint in `backend/main.py`
2. **Frontend UI**: Create component in `frontend/src/components/`
3. **API Integration**: Update `frontend/src/api.ts`
4. **Styling**: Add CSS to component or `App.css`
5. **Database**: Update `backend/models.py` and `init.sql`

### Common Tasks

**Start services**: `docker-compose up -d` or `./start.sh`
**View logs**: `docker-compose logs -f [service_name]`
**Rebuild**: `docker-compose build`
**Stop**: `docker-compose down`
**Reset DB**: `docker-compose down -v && docker-compose up -d`

### Testing

**Backend**: 
```bash
cd backend
pytest tests/
```

**Frontend**: 
```bash
cd frontend
npm test
```

**Integration**: 
```bash
docker-compose up -d
curl http://localhost:8000/api/articles
```
