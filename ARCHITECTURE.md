# System Architecture - News Insight Assistant

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                         User Browser                        │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ HTTP (Port 3000)
                         │
┌────────────────────────▼────────────────────────────────────┐
│                    Frontend (React)                         │
│  - Article Feed Display                                     │
│  - Chat Widget UI                                           │
│  - Analytics Dashboard                                      │
│  - Category Navigation                                      │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ REST API (Port 8000)
                         │
┌────────────────────────▼────────────────────────────────────┐
│                   Backend (FastAPI)                         │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  API Endpoints:                                      │  │
│  │  • GET  /api/articles                                │  │
│  │  • GET  /api/articles/{id}                           │  │
│  │  • POST /api/chat                                    │  │
│  │  • POST /api/analytics/log                           │  │
│  │  • GET  /api/analytics/dashboard                     │  │
│  └──────────────────────────────────────────────────────┘  │
└────────┬───────────────────────────────┬───────────────────┘
         │                               │
         │                               │ HTTP (Port 8001)
         │                               │
         │                   ┌───────────▼───────────────────┐
         │                   │  AI Service (LangChain)       │
         │                   │  • Article Context Analysis    │
         │                   │  • Question Answering          │
         │                   │  • Claude/GPT Integration      │
         │                   └───────────────────────────────┘
         │
         │ SQL
         │
┌────────▼──────────────────────────────────────────────────┐
│              Database (PostgreSQL)                         │
│  ┌──────────────────────────────────────────────────────┐ │
│  │  Tables:                                             │ │
│  │  • articles (news content)                           │ │
│  │  • analytics (user reading behavior)                 │ │
│  └──────────────────────────────────────────────────────┘ │
└───────────────────────────────────────────────────────────┘

External API:
┌───────────────────────────────────────────────────────────┐
│                   NewsAPI.org                             │
│  (Fetches latest news articles by category)              │
└───────────────────────────────────────────────────────────┘
```

## Component Details

### Frontend Layer (React + TypeScript)

**Technology Stack:**
- React 18.2 with TypeScript
- Axios for HTTP requests
- Recharts for data visualization
- CSS3 for styling

**Key Components:**
1. **App.tsx** - Main application component
   - Manages view state (news/dashboard)
   - Handles article selection
   - Coordinates analytics logging

2. **ArticleCard.tsx** - Individual article preview
   - Displays article thumbnail, title, description
   - Handles click events to open full article

3. **ChatWidget.tsx** - AI assistant interface
   - Floating chat panel
   - Message history management
   - Real-time AI responses

4. **Dashboard.tsx** - Analytics visualization
   - Reading statistics by category
   - Bar charts showing engagement
   - Chat usage metrics

**Data Flow:**
```
User Action → Component State Update → API Call → Backend Response → UI Update
```

### Backend Layer (FastAPI + Python)

**Technology Stack:**
- FastAPI 0.109 (async web framework)
- SQLAlchemy 2.0 (ORM)
- Pydantic (data validation)
- PostgreSQL driver (psycopg2)

**Key Modules:**

1. **main.py** - Application entry point
   - Route definitions
   - CORS middleware
   - Database session management

2. **models.py** - SQLAlchemy models
   - Article model (news content)
   - Analytics model (user behavior)

3. **schemas.py** - Pydantic schemas
   - Request/response validation
   - Type safety
   - API documentation

4. **news_service.py** - NewsAPI integration
   - Fetches articles from NewsAPI.org
   - Category mapping
   - Article deduplication

5. **database.py** - Database configuration
   - Connection pooling
   - Session factory
   - Dependency injection

**Request Flow:**
```
HTTP Request → Route Handler → Business Logic → Database/AI Service → Response
```

### AI Service Layer (LangChain + Python)

**Technology Stack:**
- LangChain 0.1 (AI orchestration)
- Anthropic Claude or OpenAI GPT
- FastAPI (service endpoint)

**Key Modules:**

1. **assistant.py** - AI logic
   - LangChain chain construction
   - Context-aware prompting
   - LLM initialization (Claude/GPT)

2. **service.py** - API service
   - Question endpoint
   - Health checks
   - Error handling

**AI Processing Flow:**
```
Question + Article Context → Prompt Template → LLM → Structured Response
```

**Prompt Engineering:**
- System prompt defines AI role and behavior
- Article context injected into prompt
- User question appended
- Chain-of-thought reasoning encouraged

### Database Layer (PostgreSQL)

**Schema Design:**

**Articles Table:**
```sql
CREATE TABLE articles (
    id SERIAL PRIMARY KEY,
    article_id VARCHAR(255) UNIQUE,
    title TEXT NOT NULL,
    content TEXT NOT NULL,
    description TEXT,
    category VARCHAR(50),
    source VARCHAR(255),
    author VARCHAR(255),
    url TEXT,
    image_url TEXT,
    published_date TIMESTAMP,
    created_at TIMESTAMP DEFAULT NOW()
);
```

**Analytics Table:**
```sql
CREATE TABLE analytics (
    id SERIAL PRIMARY KEY,
    user_id VARCHAR(255),
    article_id VARCHAR(255) REFERENCES articles(article_id),
    category VARCHAR(50),
    chat_used BOOLEAN DEFAULT FALSE,
    timestamp TIMESTAMP DEFAULT NOW()
);
```

**Indexes:**
- `idx_articles_category` - Fast category filtering
- `idx_articles_published` - Chronological sorting
- `idx_analytics_user` - User-specific queries
- `idx_analytics_category` - Category aggregations

## Data Flow Scenarios

### Scenario 1: User Browses News Feed

1. User selects category "Tech"
2. Frontend sends `GET /api/articles?category=tech`
3. Backend:
   - Fetches fresh articles from NewsAPI
   - Stores new articles in database
   - Returns articles from database
4. Frontend renders article cards

### Scenario 2: User Asks Question About Article

1. User clicks article, chat widget appears
2. User types question: "Explain this in simple terms"
3. Frontend sends:
   ```json
   POST /api/chat
   {
     "article_id": "abc123",
     "question": "Explain this in simple terms"
   }
   ```
4. Backend:
   - Retrieves article from database
   - Forwards to AI service with article context
5. AI Service:
   - Constructs prompt with article content
   - Calls Claude/GPT API
   - Returns structured answer
6. Backend returns response to frontend
7. Frontend displays AI answer in chat widget
8. Analytics logged: `chat_used = true`

### Scenario 3: User Views Dashboard

1. User clicks "Dashboard" tab
2. Frontend sends `GET /api/analytics/dashboard?user_id=default_user`
3. Backend queries analytics table:
   - Total articles read
   - Count by category
   - Chat usage rate per category
4. Backend returns aggregated data
5. Frontend renders bar charts using Recharts

## Deployment Architecture

### Docker Compose Setup

**Services:**
1. **db** - PostgreSQL 15
   - Port: 5432
   - Volume: postgres_data
   - Health checks enabled

2. **backend** - FastAPI application
   - Port: 8000
   - Depends on: db, ai-service
   - Environment: DB URL, API keys

3. **ai-service** - LangChain AI
   - Port: 8001
   - Environment: AI API keys

4. **frontend** - React development server
   - Port: 3000
   - Depends on: backend
   - Hot reload enabled

**Network:**
- All services on same Docker network
- Service discovery by name
- Internal communication via service names

## Scalability Considerations

### Current Limitations:
- Single PostgreSQL instance
- No caching layer
- Synchronous AI calls
- In-memory session management

### Future Enhancements:
1. **Add Redis** for caching
   - Cache news articles (5-15 min TTL)
   - Session management
   - Rate limiting

2. **Horizontal Scaling**
   - Load balancer (Nginx)
   - Multiple backend instances
   - Stateless design

3. **Async Processing**
   - Background jobs for news fetching
   - Queue system (Celery/RabbitMQ)
   - Scheduled article updates

4. **Database Optimization**
   - Read replicas
   - Connection pooling
   - Query optimization

## Security Considerations

**Current Implementation:**
- Environment variables for secrets
- CORS restrictions
- SQL injection prevention (ORM)
- Input validation (Pydantic)

**Production Additions:**
- HTTPS/TLS encryption
- Rate limiting
- API authentication (JWT)
- Database encryption at rest
- API key rotation
- Audit logging

## Monitoring & Observability

**Recommended Tools:**
- **Logging**: Structured logging with JSON
- **Metrics**: Prometheus + Grafana
- **Tracing**: OpenTelemetry
- **Error Tracking**: Sentry
- **Uptime**: Health check endpoints

**Key Metrics to Track:**
- Request latency (p50, p95, p99)
- AI service response time
- Database query performance
- Cache hit rates
- Error rates by endpoint
- User engagement (articles read, chat usage)

## Cost Analysis

**Monthly Costs (Estimated):**

1. **NewsAPI.org**: $0 (free tier, 100 req/day)
2. **Anthropic Claude**: 
   - ~$0.01 per question (Sonnet)
   - $10-50/month for moderate usage
3. **OpenAI GPT** (alternative):
   - ~$0.01-0.03 per question (GPT-4)
   - $10-50/month for moderate usage
4. **Server**: $0 (using university server)
5. **Database**: $0 (self-hosted PostgreSQL)

**Total**: ~$10-50/month for AI usage only
