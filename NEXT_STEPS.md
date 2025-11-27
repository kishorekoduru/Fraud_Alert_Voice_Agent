# 🚀 Ready to Start - Next Steps

## ✅ Setup Complete!

All dependencies installed and configured:
- ✅ Backend dependencies installed
- ✅ Frontend dependencies installed  
- ✅ Models downloaded
- ✅ Database initialized with 5 fraud cases
- ✅ API keys configured

---

## 🎯 Start the Application

### Option 1: Use the Start Script (Recommended)

```bash
./start_app.sh
```

This will start all three services:
1. LiveKit Server (port 7880)
2. Backend Agent (port 8080)
3. Frontend (port 3000)

### Option 2: Manual Start (3 separate terminals)

**Terminal 1 - LiveKit Server:**
```bash
livekit-server --dev
```

**Terminal 2 - Backend Agent:**
```bash
cd backend
uv run python src/agent.py dev
```

**Terminal 3 - Frontend:**
```bash
cd frontend
pnpm dev
```

---

## 🌐 Access the Application

Once started, open your browser:

**URL**: http://localhost:3000

---

## 🧪 Test the Fraud Alert Agent

### Quick Test (Scenario 1: Confirmed Safe)

1. Click "Connect" in the browser
2. When agent asks for name, say: **"John Smith"**
3. When asked for security ID, say: **"12345"**
4. Agent will read transaction details
5. When asked if you made it, say: **"Yes"**
6. Agent confirms transaction is safe

### All Test Scenarios

| Scenario | Name | Security ID | Say Yes/No | Expected Result |
|----------|------|-------------|------------|-----------------|
| **Confirmed Safe** | John Smith | 12345 | Yes | Transaction marked safe ✅ |
| **Confirmed Fraud** | Sarah Johnson | 67890 | No | Card blocked, dispute raised 🚨 |
| **Verification Failed** | Michael Chen | 99999 (wrong) | N/A | Call ends politely ❌ |

See [TESTING_GUIDE.md](./TESTING_GUIDE.md) for detailed scenarios.

---

## 📊 View Database Status

Check fraud cases anytime:
```bash
cd backend
uv run python view_cases.py
```

Reset a case for re-testing:
```bash
cd backend
uv run python view_cases.py reset "John Smith"
```

---

## 🛑 Stop the Application

If using `start_app.sh`:
- Press `Ctrl+C` in the terminal

If running manually:
- Press `Ctrl+C` in each of the 3 terminals

---

## 📹 Recording Your Demo

After testing, record a video showing:
1. All three scenarios (safe, fraud, failed)
2. Database state before and after
3. Agent conversation flow

Then post on LinkedIn with:
- Hashtags: #MurfAIVoiceAgentsChallenge #10DaysofAIVoiceAgents
- Tag: @Murf AI
- Mention: Building with Murf Falcon (fastest TTS API)

---

## 🆘 Troubleshooting

**Port already in use?**
```bash
# Kill processes on ports
lsof -ti:3000 | xargs kill -9
lsof -ti:7880 | xargs kill -9
lsof -ti:8080 | xargs kill -9
```

**Agent not responding?**
- Check all 3 services are running
- Verify API keys in `backend/.env.local`
- Check browser console for errors

**No voice output?**
- Ensure microphone permissions granted
- Check browser audio settings
- Verify Murf API key is correct

---

## 📚 Documentation

- [TESTING_GUIDE.md](./TESTING_GUIDE.md) - Test scenarios
- [API_SETUP.md](./API_SETUP.md) - API configuration
- [REQUIREMENTS.md](./REQUIREMENTS.md) - System requirements
- [Walkthrough](./.gemini/antigravity/brain/.../walkthrough.md) - Implementation details

---

## 🎉 You're All Set!

Run `./start_app.sh` and start testing your fraud alert agent!
