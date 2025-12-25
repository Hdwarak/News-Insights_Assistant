#!/bin/bash

# News Insight Assistant - Quick Start Script
# This script helps you quickly set up and run the application

echo "============================================"
echo "News Insight Assistant - Quick Start"
echo "============================================"
echo ""

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed."
    echo "Please install Docker first:"
    echo "  sudo apt-get update"
    echo "  sudo apt-get install docker.io docker-compose"
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed."
    echo "Please install Docker Compose first."
    exit 1
fi

echo "✓ Docker is installed"
echo "✓ Docker Compose is installed"
echo ""

# Check if .env file exists
if [ ! -f .env ]; then
    echo "⚠️  .env file not found. Creating from template..."
    if [ -f .env.example ]; then
        cp .env.example .env
        echo "✓ Created .env file from .env.example"
        echo ""
        echo "⚠️  IMPORTANT: Please edit .env file and add your API keys:"
        echo "   - NEWS_API_KEY (get from https://newsapi.org/)"
        echo "   - ANTHROPIC_API_KEY or OPENAI_API_KEY"
        echo ""
        read -p "Press Enter after you've added your API keys to .env..."
    else
        echo "❌ .env.example not found. Please create .env manually."
        exit 1
    fi
fi

echo "✓ .env file exists"
echo ""

# Check if API keys are set
if ! grep -q "NEWS_API_KEY=your_newsapi_key_here" .env && \
   grep -q "NEWS_API_KEY=" .env; then
    echo "✓ NEWS_API_KEY appears to be set"
else
    echo "⚠️  NEWS_API_KEY may not be set correctly in .env"
fi

if ! grep -q "ANTHROPIC_API_KEY=your_anthropic_key_here" .env && \
   grep -q "ANTHROPIC_API_KEY=" .env; then
    echo "✓ ANTHROPIC_API_KEY appears to be set"
elif ! grep -q "OPENAI_API_KEY=your_openai_key_here" .env && \
     grep -q "OPENAI_API_KEY=" .env; then
    echo "✓ OPENAI_API_KEY appears to be set"
else
    echo "⚠️  Neither ANTHROPIC_API_KEY nor OPENAI_API_KEY appears to be set"
fi

echo ""
echo "============================================"
echo "Building and Starting Services..."
echo "============================================"
echo ""

# Stop any existing containers
echo "Stopping existing containers..."
docker-compose down 2>/dev/null

# Build and start containers
echo "Building containers (this may take a few minutes)..."
docker-compose build

if [ $? -ne 0 ]; then
    echo "❌ Build failed. Please check the error messages above."
    exit 1
fi

echo ""
echo "Starting services..."
docker-compose up -d

if [ $? -ne 0 ]; then
    echo "❌ Failed to start services. Please check the error messages above."
    exit 1
fi

echo ""
echo "============================================"
echo "Waiting for services to be ready..."
echo "============================================"
echo ""

# Wait for services to be healthy
sleep 5

# Check service status
echo "Checking service status..."
docker-compose ps

echo ""
echo "============================================"
echo "🎉 Setup Complete!"
echo "============================================"
echo ""
echo "Access the application:"
echo "  📰 Frontend:  http://localhost:3000"
echo "  🔧 API Docs:  http://localhost:8000/docs"
echo "  🤖 AI Health: http://localhost:8001/health"
echo ""
echo "Useful commands:"
echo "  View logs:        docker-compose logs -f"
echo "  Stop services:    docker-compose down"
echo "  Restart services: docker-compose restart"
echo ""
echo "For detailed documentation, see SETUP.md"
echo ""
