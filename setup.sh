#!/bin/bash

# Setup script for Day 6 Fraud Alert Voice Agent
# This script helps configure environment files for both backend and frontend

set -e

echo "========================================="
echo "Day 6 Fraud Alert Voice Agent - Setup"
echo "========================================="
echo ""

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Function to print colored output
print_success() {
    echo -e "${GREEN}✓${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}⚠${NC} $1"
}

print_error() {
    echo -e "${RED}✗${NC} $1"
}

# Check if running from project root
if [ ! -d "backend" ] || [ ! -d "frontend" ]; then
    print_error "Please run this script from the project root directory"
    exit 1
fi

echo "Step 1: Backend Environment Setup"
echo "-----------------------------------"

# Backend setup
cd backend

if [ -f ".env.local" ]; then
    print_warning "backend/.env.local already exists"
    read -p "Do you want to overwrite it? (y/N): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        print_warning "Skipping backend .env.local creation"
    else
        cp .env.example .env.local
        print_success "Created backend/.env.local from template"
    fi
else
    cp .env.example .env.local
    print_success "Created backend/.env.local from template"
fi

echo ""
echo "Step 2: Frontend Environment Setup"
echo "-----------------------------------"

cd ../frontend

if [ -f ".env.local" ]; then
    print_warning "frontend/.env.local already exists"
    read -p "Do you want to overwrite it? (y/N): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        print_warning "Skipping frontend .env.local creation"
    else
        cp .env.example .env.local
        print_success "Created frontend/.env.local from template"
    fi
else
    cp .env.example .env.local
    print_success "Created frontend/.env.local from template"
fi

cd ..

echo ""
echo "Step 3: API Keys Configuration"
echo "-------------------------------"
echo ""
echo "You need to configure the following API keys:"
echo ""
echo "Backend (.env.local):"
echo "  1. GOOGLE_API_KEY     - Get from: https://aistudio.google.com/app/apikey"
echo "  2. MURF_API_KEY       - Get from: https://murf.ai/api/docs"
echo "  3. DEEPGRAM_API_KEY   - Get from: https://console.deepgram.com/"
echo ""
echo "For local development, LiveKit credentials are already set to default values."
echo "For production, update LIVEKIT_URL, LIVEKIT_API_KEY, and LIVEKIT_API_SECRET."
echo ""
print_warning "Please edit backend/.env.local and add your API keys"
echo ""

read -p "Do you want to open backend/.env.local now? (y/N): " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    if command -v code &> /dev/null; then
        code backend/.env.local
    elif command -v nano &> /dev/null; then
        nano backend/.env.local
    elif command -v vim &> /dev/null; then
        vim backend/.env.local
    else
        print_warning "No editor found. Please manually edit backend/.env.local"
    fi
fi

echo ""
echo "Step 4: Install Dependencies"
echo "-----------------------------"
echo ""

read -p "Do you want to install backend dependencies now? (y/N): " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "Installing backend dependencies with uv..."
    cd backend
    if command -v uv &> /dev/null; then
        uv sync
        print_success "Backend dependencies installed"
    else
        print_error "uv not found. Install it with: curl -LsSf https://astral.sh/uv/install.sh | sh"
    fi
    cd ..
fi

echo ""
read -p "Do you want to install frontend dependencies now? (y/N): " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "Installing frontend dependencies with pnpm..."
    cd frontend
    if command -v pnpm &> /dev/null; then
        pnpm install
        print_success "Frontend dependencies installed"
    else
        print_error "pnpm not found. Install it with: npm install -g pnpm"
    fi
    cd ..
fi

echo ""
echo "Step 5: Download Required Models"
echo "---------------------------------"
echo ""

read -p "Do you want to download required models now? (y/N): " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    cd backend
    if command -v uv &> /dev/null; then
        uv run python src/agent.py download-files
        print_success "Models downloaded"
    else
        print_error "uv not found. Please install dependencies first"
    fi
    cd ..
fi

echo ""
echo "Step 6: Initialize Database"
echo "---------------------------"
echo ""

read -p "Do you want to initialize the fraud database now? (y/N): " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    cd backend
    if command -v uv &> /dev/null; then
        uv run python -c "from src.fraud_database import init_database; init_database()"
        print_success "Database initialized with sample fraud cases"
    else
        print_error "uv not found. Please install dependencies first"
    fi
    cd ..
fi

echo ""
echo "========================================="
echo "Setup Complete!"
echo "========================================="
echo ""
echo "Next steps:"
echo "  1. Ensure all API keys are configured in backend/.env.local"
echo "  2. Run: ./start_app.sh"
echo "  3. Open: http://localhost:3000"
echo ""
echo "For detailed instructions, see:"
echo "  - API_SETUP.md (API key setup guide)"
echo "  - REQUIREMENTS.md (system requirements)"
echo "  - TESTING_GUIDE.md (testing scenarios)"
echo ""
print_success "Ready to start!"
