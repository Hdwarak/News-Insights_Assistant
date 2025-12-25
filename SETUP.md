# Setup Guide - News Insight Assistant

## Overview
This guide will walk you through setting up and running the News Insight Assistant on your university Linux server.

## Prerequisites

### Required Software
- Docker (version 20.10+)
- Docker Compose (version 1.29+)
- Git (for version control)

### API Keys Required
1. **NewsAPI.org** (Free tier available)
   - Sign up at: https://newsapi.org/
   - Free tier: 100 requests/day, 1000 requests/month
   
2. **AI Service** (Choose one):
   - **Anthropic Claude** (Recommended)
     - Sign up at: https://console.anthropic.com/
     - Get API key from dashboard
   - **OR OpenAI GPT**
     - Sign up at: https://platform.openai.com/
     - Get API key from dashboard

## Step-by-Step Setup

### 1. Install Docker (if not already installed)

```bash
# Update package index
sudo apt-get update

# Install dependencies
sudo apt-get install -y \
    apt-transport-https \
    ca-certificates \
    curl \
    gnupg \
    lsb-release

# Add Docker's official GPG key
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /usr/share/keyrings/docker-archive-keyring.gpg

# Set up stable repository
echo \
  "deb [arch=amd64 signed-by=/usr/share/keyrings/docker-archive-keyring.gpg] https://download.docker.com/linux/ubuntu \
  $(lsb_release -cs) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

# Install Docker Engine
sudo apt-get update
sudo apt-get install -y docker-ce docker-ce-cli containerd.io

# Install Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/download/1.29.2/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose

# Add your user to docker group (to run without sudo)
sudo usermod -aG docker $USER
newgrp docker

# Verify installation
docker --version
docker-compose --version
```

### 2. Clone/Upload the Project

```bash
# If using Git
git clone <your-repository-url>
cd news-insight-assistant

# OR if uploading manually, just navigate to the directory
cd news-insight-assistant
```

### 3. Configure Environment Variables

```bash
# Copy the example environment file
cp .env.example .env

# Edit the .env file with your API keys
nano .env
```

Add your API keys:
```env
# News API
NEWS_API_KEY=your_actual_newsapi_key_here

# Choose ONE AI provider:
# For Anthropic (recommended)
ANTHROPIC_API_KEY=your_actual_anthropic_key_here

# OR for OpenAI
OPENAI_API_KEY=your_actual_openai_key_here

# Database (default values are fine)
POSTGRES_USER=newsuser
POSTGRES_PASSWORD=newspass
POSTGRES_DB=newsdb
DATABASE_URL=postgresql://newsuser:newspass@db:5432/newsdb
```

### 4. Build and Run the Application

```bash
# Build all containers (first time)
docker-compose build

# Start all services
docker-compose up -d

# View logs (optional)
docker-compose logs -f

# To stop viewing logs, press Ctrl+C
```

### 5. Verify Everything is Running

Check all services are up:
```bash
docker-compose ps
```

You should see 4 services running:
- `news_db` (PostgreSQL)
- `news_backend` (FastAPI)
- `news_ai_service` (LangChain AI)
- `news_frontend` (React)

### 6. Access the Application

Open your browser and navigate to:
- **Frontend**: http://localhost:3000 (or http://your-server-ip:3000)
- **Backend API Docs**: http://localhost:8000/docs
- **AI Service Health**: http://localhost:8001/health

## Usage

### Using the News Platform

1. **Browse Articles**: 
   - Click on category tabs to filter news
   - Articles are automatically fetched from NewsAPI

2. **Read an Article**:
   - Click on any article card to view full content
   - Chat widget automatically appears

3. **Ask AI Questions**:
   - Type questions in the chat widget
   - Examples:
     - "Summarize this article in 3 points"
     - "What is the background of this event?"
     - "Explain this in simple terms"
     - "What are the key takeaways?"

4. **View Analytics**:
   - Click "Dashboard" tab
   - See your reading habits by category
   - Track chat usage statistics

## Troubleshooting

### Port Already in Use
If you get port conflicts:
```bash
# Change ports in docker-compose.yml
# For example, change "3000:3000" to "3001:3000"
```

### Services Not Starting
```bash
# Check logs for specific service
docker-compose logs backend
docker-compose logs ai-service
docker-compose logs frontend
docker-compose logs db

# Restart all services
docker-compose restart
```

### Database Connection Issues
```bash
# Recreate database
docker-compose down -v
docker-compose up -d
```

### AI Service Errors
- Verify your API key is correct in `.env`
- Check you have credits/quota remaining
- View logs: `docker-compose logs ai-service`

### Frontend Can't Connect to Backend
```bash
# Ensure backend is running
docker-compose ps

# Check backend logs
docker-compose logs backend

# Verify REACT_APP_API_URL in docker-compose.yml
```

## Development Mode

### Running Services Individually

**Backend**:
```bash
cd backend
pip install -r requirements.txt
export DATABASE_URL=postgresql://newsuser:newspass@localhost:5432/newsdb
export NEWS_API_KEY=your_key
uvicorn main:app --reload --port 8000
```

**AI Service**:
```bash
cd ai-service
pip install -r requirements.txt
export ANTHROPIC_API_KEY=your_key  # or OPENAI_API_KEY
python service.py
```

**Frontend**:
```bash
cd frontend
npm install
REACT_APP_API_URL=http://localhost:8000 npm start
```

## Updating the Application

```bash
# Pull latest changes (if using Git)
git pull

# Rebuild containers
docker-compose down
docker-compose build
docker-compose up -d
```

## Stopping the Application

```bash
# Stop all services
docker-compose down

# Stop and remove all data (including database)
docker-compose down -v
```

## Performance Tips

### For Production Deployment

1. **Use Nginx as Reverse Proxy**:
```bash
# Install Nginx
sudo apt-get install nginx

# Configure as reverse proxy
# Forward port 80 to frontend:3000
# Forward /api to backend:8000
```

2. **Enable HTTPS**:
```bash
# Use Let's Encrypt
sudo apt-get install certbot python3-certbot-nginx
sudo certbot --nginx -d yourdomain.com
```

3. **Optimize Database**:
```bash
# Add indexes in production
# Regular backups with pg_dump
```

4. **Monitor Resources**:
```bash
# Check container resource usage
docker stats
```

## Backup and Restore

### Backup Database
```bash
docker exec news_db pg_dump -U newsuser newsdb > backup.sql
```

### Restore Database
```bash
cat backup.sql | docker exec -i news_db psql -U newsuser -d newsdb
```

## Support

For issues:
1. Check logs: `docker-compose logs`
2. Verify environment variables in `.env`
3. Ensure all API keys are valid
4. Check Docker resources: `docker stats`

## Next Steps

- Add user authentication
- Implement caching with Redis
- Add more AI features (sentiment analysis, topic modeling)
- Deploy to cloud (AWS, GCP, Azure)
- Add email notifications for trending topics
