# Project Requirements - Day 6 Fraud Alert Voice Agent

## System Requirements

### Operating System
- **macOS** (current setup)
- Linux (supported)
- Windows (with WSL recommended)

### Software Prerequisites

1. **Python 3.9+**
   - Check: `python3 --version`
   - Install: https://www.python.org/downloads/

2. **uv Package Manager**
   - Check: `uv --version`
   - Install: `curl -LsSf https://astral.sh/uv/install.sh | sh`
   - Docs: https://docs.astral.sh/uv/

3. **Node.js 18+**
   - Check: `node --version`
   - Install: https://nodejs.org/

4. **pnpm**
   - Check: `pnpm --version`
   - Install: `npm install -g pnpm`

5. **LiveKit Server** (for local development)
   - Check: `livekit-server --version`
   - Install: `brew install livekit`
   - Alternative: Use LiveKit Cloud (no local server needed)

6. **LiveKit CLI** (optional but recommended)
   - Check: `lk --version`
   - Install: https://docs.livekit.io/home/cli/cli-setup

---

## API Keys Required

### Essential APIs (Required for basic functionality)

| Service | Purpose | Free Tier | Sign Up Link |
|---------|---------|-----------|--------------|
| **LiveKit** | Voice infrastructure | 50 GB/month or local | https://cloud.livekit.io/ |
| **Google Gemini** | LLM (conversation) | Yes | https://aistudio.google.com/ |
| **Murf AI** | TTS (voice synthesis) | Trial | https://murf.ai/ |
| **Deepgram** | STT (speech recognition) | $200 credit | https://console.deepgram.com/ |

See [API_SETUP.md](./API_SETUP.md) for detailed setup instructions.

---

## Python Dependencies

All Python dependencies are managed by `uv` and defined in `backend/pyproject.toml`:

### Core Dependencies
- `livekit-agents[assemblyai,deepgram,google,silero,turn-detector]~=1.2`
- `livekit-murf>=0.1.0`
- `livekit-plugins-noise-cancellation~=0.2`
- `python-dotenv`

### Development Dependencies
- `pytest`
- `pytest-asyncio`
- `ruff`

### Installation
```bash
cd backend
uv sync
```

---

## Node.js Dependencies

Frontend dependencies are managed by `pnpm` and defined in `frontend/package.json`:

### Installation
```bash
cd frontend
pnpm install
```

---

## Database Requirements

### SQLite (Built-in)
- **Version**: 3.x (comes with Python)
- **Storage**: File-based (`backend/src/fraud_cases.db`)
- **No installation needed** - part of Python standard library

---

## Environment Variables

### Backend (.env.local)

Create `backend/.env.local` with:

```bash
# LiveKit Configuration
LIVEKIT_URL=ws://127.0.0.1:7880          # Local server
LIVEKIT_API_KEY=devkey                    # Local dev key
LIVEKIT_API_SECRET=secret                 # Local dev secret

# AI Model APIs
GOOGLE_API_KEY=your_google_api_key_here
MURF_API_KEY=your_murf_api_key_here
DEEPGRAM_API_KEY=your_deepgram_api_key_here
```

### Frontend (.env.local)

Create `frontend/.env.local` with:

```bash
# LiveKit Configuration
LIVEKIT_API_KEY=devkey
LIVEKIT_API_SECRET=secret
LIVEKIT_URL=ws://127.0.0.1:7880

# Optional
NEXT_PUBLIC_APP_CONFIG_ENDPOINT=
SANDBOX_ID=
```

---

## Installation Steps

### 1. Clone/Download Project
```bash
cd /Users/kodurukishore/Downloads/Fraud_Alert_Voice_Agent
```

### 2. Backend Setup
```bash
cd backend

# Install dependencies
uv sync

# Create environment file
cp .env.example .env.local
# Edit .env.local with your API keys

# Download required models
uv run python src/agent.py download-files

# Initialize database
uv run python -c "from src.fraud_database import init_database; init_database()"

# Run tests (optional)
uv run pytest -v
```

### 3. Frontend Setup
```bash
cd ../frontend

# Install dependencies
pnpm install

# Create environment file
cp .env.example .env.local
# Edit .env.local with LiveKit credentials
```

### 4. Verify Installation
```bash
# Check backend
cd backend
uv run python --version
uv run python -c "import livekit; print('LiveKit OK')"

# Check frontend
cd ../frontend
pnpm --version
node --version
```

---

## Running the Application

### Option 1: Use Convenience Script (Recommended)
```bash
# From project root
chmod +x start_app.sh
./start_app.sh
```

This starts:
1. LiveKit Server (port 7880)
2. Backend Agent (port 8080)
3. Frontend (port 3000)

### Option 2: Manual Start (3 terminals)

**Terminal 1 - LiveKit Server**:
```bash
livekit-server --dev
```

**Terminal 2 - Backend Agent**:
```bash
cd backend
uv run python src/agent.py dev
```

**Terminal 3 - Frontend**:
```bash
cd frontend
pnpm dev
```

### Access Application
Open browser: http://localhost:3000

---

## Port Requirements

| Service | Port | Configurable |
|---------|------|--------------|
| LiveKit Server | 7880 | Yes |
| Backend Agent | 8080 | Yes |
| Frontend | 3000 | Yes |

**Firewall**: Ensure these ports are not blocked.

---

## Disk Space Requirements

- **Backend**: ~500 MB (includes models)
- **Frontend**: ~300 MB (node_modules)
- **Database**: <1 MB (SQLite)
- **Total**: ~800 MB

---

## Memory Requirements

- **Minimum**: 4 GB RAM
- **Recommended**: 8 GB RAM
- **Running**: ~1-2 GB (all services)

---

## Network Requirements

### For Local Development
- No internet required (after initial setup)
- All services run locally

### For LiveKit Cloud
- Stable internet connection
- WebSocket support (wss://)
- Bandwidth: ~50-100 kbps per active session

---

## Troubleshooting

### Common Issues

**1. "uv: command not found"**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**2. "livekit-server: command not found"**
```bash
brew install livekit
```

**3. "Port already in use"**
```bash
# Find and kill process
lsof -ti:3000 | xargs kill -9
lsof -ti:7880 | xargs kill -9
```

**4. "Module not found" errors**
```bash
cd backend
uv sync --reinstall
```

**5. "Database not initialized"**
```bash
cd backend
uv run python -c "from src.fraud_database import init_database; init_database()"
```

---

## Development Tools (Optional)

### Recommended
- **VS Code** with Python extension
- **Postman** for API testing
- **DB Browser for SQLite** for database inspection

### Useful Commands
```bash
# View database
cd backend
uv run python view_cases.py

# Run specific test
uv run pytest tests/test_fraud_agent.py::test_name -v

# Format code
uv run ruff format

# Lint code
uv run ruff check
```

---

## Production Deployment

For production deployment, see:
- [LiveKit Deployment Guide](https://docs.livekit.io/agents/ops/deployment/)
- Use LiveKit Cloud instead of local server
- Set up proper environment variables
- Use production-grade database (PostgreSQL recommended)
- Enable SSL/TLS
- Set up monitoring and logging

---

## Support

- **LiveKit Docs**: https://docs.livekit.io/
- **API Setup**: See [API_SETUP.md](./API_SETUP.md)
- **Testing Guide**: See [TESTING_GUIDE.md](./TESTING_GUIDE.md)
- **Walkthrough**: See artifacts in `.gemini/antigravity/brain/`

---

## Quick Checklist

Before running the application, ensure:

- [ ] Python 3.9+ installed
- [ ] uv package manager installed
- [ ] Node.js 18+ installed
- [ ] pnpm installed
- [ ] LiveKit server installed (or using cloud)
- [ ] Backend dependencies installed (`uv sync`)
- [ ] Frontend dependencies installed (`pnpm install`)
- [ ] Backend `.env.local` created with all API keys
- [ ] Frontend `.env.local` created with LiveKit credentials
- [ ] Models downloaded (`uv run python src/agent.py download-files`)
- [ ] Database initialized
- [ ] All tests passing (`uv run pytest`)

✅ **Ready to run**: `./start_app.sh`
