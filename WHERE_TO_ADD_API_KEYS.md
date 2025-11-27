# 📍 Where to Add Your API Keys

## Step 1: Backend API Keys

**File Location**: `backend/.env.local`

I've already created this file for you. Open it and replace the placeholder values:

```bash
# Open the file in your editor
code backend/.env.local
# OR
nano backend/.env.local
```

**What to edit**:
```bash
LIVEKIT_URL=ws://127.0.0.1:7880          # ✅ Keep as-is for local dev
LIVEKIT_API_KEY=devkey                    # ✅ Keep as-is for local dev
LIVEKIT_API_SECRET=secret                 # ✅ Keep as-is for local dev

# 👇 REPLACE THESE THREE WITH YOUR ACTUAL API KEYS:
GOOGLE_API_KEY=                           # ❌ Add your key here
MURF_API_KEY=                             # ❌ Add your key here
DEEPGRAM_API_KEY=                         # ❌ Add your key here
```

**After editing, it should look like**:
```bash
LIVEKIT_URL=ws://127.0.0.1:7880
LIVEKIT_API_KEY=devkey
LIVEKIT_API_SECRET=secret
GOOGLE_API_KEY=AIzaSyAbc123...YourActualKey
MURF_API_KEY=mrf_abc123...YourActualKey
DEEPGRAM_API_KEY=abc123...YourActualKey
```

---

## Step 2: Frontend API Keys

**File Location**: `frontend/.env.local`

I've already created this file for you. For local development, it's already configured correctly:

```bash
LIVEKIT_API_KEY=devkey                    # ✅ Already correct
LIVEKIT_API_SECRET=secret                 # ✅ Already correct
LIVEKIT_URL=ws://127.0.0.1:7880          # ✅ Already correct

NEXT_PUBLIC_APP_CONFIG_ENDPOINT=          # ✅ Leave empty
SANDBOX_ID=                               # ✅ Leave empty
```

**No changes needed for local development!**

---

## How to Get Each API Key

### 1️⃣ Google Gemini API Key
1. Go to: https://aistudio.google.com/app/apikey
2. Click "Create API Key"
3. Copy the key
4. Paste into `backend/.env.local` as `GOOGLE_API_KEY=your_key_here`

### 2️⃣ Murf AI API Key
1. Go to: https://murf.ai/
2. Sign up for an account
3. Navigate to API section
4. Generate API key
5. Paste into `backend/.env.local` as `MURF_API_KEY=your_key_here`

### 3️⃣ Deepgram API Key
1. Go to: https://console.deepgram.com/signup
2. Create account (get $200 free credit)
3. Go to API Keys section
4. Create new API key
5. Paste into `backend/.env.local` as `DEEPGRAM_API_KEY=your_key_here`

---

## Quick Commands

### Open backend/.env.local to edit:
```bash
# Using VS Code
code backend/.env.local

# Using nano
nano backend/.env.local

# Using vim
vim backend/.env.local
```

### Verify your configuration:
```bash
# Check backend config
cat backend/.env.local

# Check frontend config
cat frontend/.env.local
```

---

## Example: Complete backend/.env.local

```bash
LIVEKIT_URL=ws://127.0.0.1:7880
LIVEKIT_API_KEY=devkey
LIVEKIT_API_SECRET=secret
GOOGLE_API_KEY=AIzaSyDXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
MURF_API_KEY=mrf_XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
DEEPGRAM_API_KEY=XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
```

---

## After Adding API Keys

Run these commands to complete setup:

```bash
# 1. Install backend dependencies
cd backend
uv sync

# 2. Download required models
uv run python src/agent.py download-files

# 3. Initialize database
uv run python -c "from src.fraud_database import init_database; init_database()"

# 4. Install frontend dependencies
cd ../frontend
pnpm install

# 5. Start the application
cd ..
./start_app.sh
```

---

## Troubleshooting

**"API key not found" error?**
- Make sure you saved the `.env.local` file after editing
- Check there are no extra spaces or quotes around the keys
- Restart the application after changing environment variables

**"Invalid API key" error?**
- Double-check you copied the complete key
- Verify the key is active in the provider's dashboard
- Make sure you're using the correct key for each service

---

## File Locations Summary

| File | Purpose | Action Required |
|------|---------|-----------------|
| `backend/.env.local` | Backend API keys | ✏️ **ADD 3 API KEYS** |
| `frontend/.env.local` | Frontend config | ✅ Already configured |

**Only `backend/.env.local` needs your API keys!**
