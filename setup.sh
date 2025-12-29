#!/bin/bash

echo "🚀 Technical Test FastAPI - Setup Script"
echo "========================================="
echo ""

# Check Python version
echo "📋 Checking Python version..."
python_version=$(python3.11 --version 2>&1)
if [ $? -eq 0 ]; then
    echo "✅ $python_version found"
else
    echo "❌ Python 3.11 not found. Please install Python 3.11.8"
    exit 1
fi

# Create virtual environment
echo ""
echo "📦 Creating virtual environment..."
python3.11 -m venv venv
echo "✅ Virtual environment created"

# Activate virtual environment
echo ""
echo "🔄 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo ""
echo "📥 Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt
echo "✅ Dependencies installed"

# Copy .env file
echo ""
echo "⚙️  Setting up environment variables..."
if [ ! -f .env ]; then
    cp .env.example .env
    echo "✅ .env file created (please review and update if needed)"
else
    echo "ℹ️  .env file already exists"
fi

# Start PostgreSQL
echo ""
echo "🐘 Starting PostgreSQL with Docker..."
docker-compose up -d
echo "⏳ Waiting for PostgreSQL to be ready..."
sleep 5
echo "✅ PostgreSQL is running"

# Run migrations
echo ""
echo "🔄 Running database migrations..."
alembic revision --autogenerate -m "Initial migration"
alembic upgrade head
echo "✅ Migrations completed"

# Initialize database
echo ""
echo "🌱 Initializing database (user + seeds)..."
python -c "from app.db.session import SessionLocal; from app.db.init_db import init_db; db = SessionLocal(); init_db(db); db.close()"
echo "✅ Database initialized"

echo ""
echo "========================================="
echo "✅ Setup completed successfully!"
echo ""
echo "📋 Initial credentials:"
echo "   Email: admin@example.com"
echo "   Password: admin123"
echo ""
echo "🚀 To start the server, run:"
echo "   source venv/bin/activate"
echo "   uvicorn app.main:app --reload"
echo ""
echo "📚 API Documentation:"
echo "   http://localhost:8000/docs"
echo "========================================="