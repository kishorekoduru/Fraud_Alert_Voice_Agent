# API Setup Guide - Day 6 Fraud Alert Voice Agent

## Required APIs and Services

To run this project successfully, you need API keys from the following services:

### 1. LiveKit (Required)
**Purpose**: Real-time voice communication infrastructure

**Options**:

#### Option A: Local Development (Recommended for testing)
- No API keys needed
- Uses local LiveKit server
- Configuration:
  ```
  LIVEKIT_URL=ws://127.0.0.1:7880
  LIVEKIT_API_KEY=devkey
  LIVEKIT_API_SECRET=secret
  ```

#### Option B: LiveKit Cloud (For production)
- **Sign up**: https://cloud.livekit.io/
- **Get credentials**: 
  1. Create a new project
  2. Go to Settings → Keys
  3. Copy your API Key, API Secret, and WebSocket URL
- **Configuration**:
  ```
  LIVEKIT_URL=wss://<your-project>.livekit.cloud
  LIVEKIT_API_KEY=<your-api-key>
  LIVEKIT_API_SECRET=<your-api-secret>
  ```

---

### 2. Google Gemini API (Required)
**Purpose**: Large Language Model (LLM) for conversation intelligence

- **Sign up**: https://aistudio.google.com/
- **Get API Key**: https://aistudio.google.com/app/apikey
- **Free tier**: Yes (generous quota for testing)
- **Model used**: `gemini-2.5-flash`

**Steps**:
1. Go to Google AI Studio
2. Click "Get API Key"
3. Create a new API key or use existing
4. Copy the key

---

### 3. Murf AI API (Required)
**Purpose**: Text-to-Speech (TTS) - Fastest TTS API (Falcon)

- **Sign up**: https://murf.ai/
- **Get API Key**: https://murf.ai/api/docs
- **Voice used**: `en-US-matthew` with Conversation style
- **Note**: Part of the Murf AI Voice Agent Challenge

**Steps**:
1. Sign up for Murf AI account
2. Navigate to API section
3. Generate API key
4. Copy the key

---

### 4. Deepgram API (Required)
**Purpose**: Speech-to-Text (STT) for voice recognition

- **Sign up**: https://console.deepgram.com/signup
- **Get API Key**: https://console.deepgram.com/
- **Free tier**: $200 credit (sufficient for testing)
- **Model used**: `nova-3`

**Steps**:
1. Create Deepgram account
2. Go to API Keys section
3. Create a new API key
4. Copy the key

---

## Environment Setup

### Backend Configuration

1. **Navigate to backend directory**:
   ```bash
   cd backend
   ```

2. **Copy the example file**:
   ```bash
   cp .env.example .env.local
   ```

3. **Edit `.env.local`** with your API keys:
   ```bash
   # For local development
   LIVEKIT_URL=ws://127.0.0.1:7880
   LIVEKIT_API_KEY=devkey
   LIVEKIT_API_SECRET=secret
   
   # AI Model APIs
   GOOGLE_API_KEY=your_google_api_key_here
   MURF_API_KEY=your_murf_api_key_here
   DEEPGRAM_API_KEY=your_deepgram_api_key_here
   ```

### Frontend Configuration

1. **Navigate to frontend directory**:
   ```bash
   cd frontend
   ```

2. **Copy the example file**:
   ```bash
   cp .env.example .env.local
   ```

3. **Edit `.env.local`** with LiveKit credentials:
   ```bash
   # For local development
   LIVEKIT_API_KEY=devkey
   LIVEKIT_API_SECRET=secret
   LIVEKIT_URL=ws://127.0.0.1:7880
   
   # Leave these empty for local development
   NEXT_PUBLIC_APP_CONFIG_ENDPOINT=
   SANDBOX_ID=
   ```

---

## Quick Setup Script

Run these commands to set up both environments:

```bash
# Backend setup
cd backend
cp .env.example .env.local
# Then edit .env.local with your API keys

# Frontend setup
cd ../frontend
cp .env.example .env.local
# Then edit .env.local with your LiveKit credentials

# Return to root
cd ..
```

---

## Automated Setup (Using LiveKit CLI)

If you're using LiveKit Cloud, you can auto-populate credentials:

```bash
# Install LiveKit CLI
brew install livekit

# Authenticate with LiveKit Cloud
lk cloud auth

# Auto-populate backend .env.local
cd backend
lk app env -w -d .env.local

# Auto-populate frontend .env.local
cd ../frontend
lk app env -w -d .env.local
```

**Note**: You still need to manually add Google, Murf, and Deepgram API keys to `backend/.env.local`.

---

## Verification

### Check Backend Configuration

```bash
cd backend
cat .env.local
```

Should show all 6 variables set:
- ✅ LIVEKIT_URL
- ✅ LIVEKIT_API_KEY
- ✅ LIVEKIT_API_SECRET
- ✅ GOOGLE_API_KEY
- ✅ MURF_API_KEY
- ✅ DEEPGRAM_API_KEY

### Check Frontend Configuration

```bash
cd frontend
cat .env.local
```

Should show:
- ✅ LIVEKIT_API_KEY
- ✅ LIVEKIT_API_SECRET
- ✅ LIVEKIT_URL

---

## Cost Estimates

| Service | Free Tier | Cost After Free Tier |
|---------|-----------|---------------------|
| **LiveKit Local** | Unlimited | Free (self-hosted) |
| **LiveKit Cloud** | 50 GB/month | ~$0.0008/min |
| **Google Gemini** | 15 requests/min | Free tier generous |
| **Murf AI** | Trial available | Check pricing page |
| **Deepgram** | $200 credit | ~$0.0043/min |

**Estimated cost for testing**: $0 (using free tiers)

---

## Troubleshooting

### "API Key not found" errors

1. Ensure `.env.local` files exist in both `backend/` and `frontend/`
2. Check that all API keys are properly set (no quotes needed)
3. Restart the application after changing environment variables

### "Connection failed" errors

1. For local development, ensure `livekit-server` is running:
   ```bash
   livekit-server --dev
   ```
2. Check that LIVEKIT_URL matches your setup (ws:// for local, wss:// for cloud)

### "Invalid API key" errors

1. Verify each API key is correct (copy-paste from provider)
2. Check for extra spaces or newlines in `.env.local`
3. Ensure API keys have proper permissions enabled

---

## Next Steps

After setting up all API keys:

1. **Install dependencies**:
   ```bash
   cd backend && uv sync
   cd ../frontend && pnpm install
   ```

2. **Download required models**:
   ```bash
   cd backend
   uv run python src/agent.py download-files
   ```

3. **Start the application**:
   ```bash
   cd ..
   ./start_app.sh
   ```

4. **Test the agent**: Open http://localhost:3000

---

## Security Notes

⚠️ **Important**:
- Never commit `.env.local` files to git
- Keep API keys secure and private
- Rotate keys if accidentally exposed
- Use separate keys for development and production
- Monitor API usage to avoid unexpected charges

---

## Support Links

- **LiveKit Docs**: https://docs.livekit.io/
- **Google AI Studio**: https://aistudio.google.com/
- **Murf AI Docs**: https://murf.ai/api/docs
- **Deepgram Docs**: https://developers.deepgram.com/
- **Project Issues**: Check the GitHub repository
