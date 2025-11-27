# Day 6 - Fraud Alert Voice Agent

## 🎯 Overview

A professional fraud alert voice agent for SecureBank that:
- Loads suspicious transaction cases from SQLite database
- Verifies customer identity with security identifier
- Presents transaction details clearly
- Updates case status based on customer confirmation
- Handles three outcomes: confirmed_safe, confirmed_fraud, verification_failed

## 🚀 Quick Start

### 1. Start the Application

```bash
./start_app.sh
```

This starts:
- LiveKit Server (dev mode)
- Backend fraud alert agent
- Frontend at http://localhost:3000

### 2. Open Browser

Navigate to http://localhost:3000 and connect to the agent.

### 3. Test Scenarios

See [TESTING_GUIDE.md](../TESTING_GUIDE.md) for detailed test cases.

**Quick Test**:
- Say: "John Smith" when asked for name
- Say: "12345" when asked for security identifier  
- Say: "Yes" or "No" when asked if you made the transaction

## 📊 Database

### View All Cases

```bash
cd backend
uv run python view_cases.py
```

### Reset a Case for Re-testing

```bash
cd backend
uv run python view_cases.py reset "John Smith"
```

## 🧪 Run Tests

```bash
cd backend
uv run pytest tests/test_fraud_agent.py -v
```

All 8 tests should pass:
- ✅ Database initialization
- ✅ Case retrieval by username
- ✅ Status updates (safe, fraud, failed)
- ✅ Case reset functionality
- ✅ Data integrity

## 📁 New Files

- `backend/src/fraud_database.py` - Database operations
- `backend/src/sample_fraud_data.py` - 5 sample fraud cases
- `backend/src/fraud_cases.db` - SQLite database (auto-created)
- `backend/tests/test_fraud_agent.py` - Test suite
- `backend/view_cases.py` - Helper script to view/reset cases
- `TESTING_GUIDE.md` - Quick testing reference

## 🎭 Agent Features

**Three Database Tools**:
1. `load_fraud_case(username)` - Load pending case from database
2. `verify_security_identifier(code)` - Verify customer identity
3. `update_case_status(confirmed)` - Update case based on customer response

**Conversation Flow**:
1. Greet → Introduce as fraud department
2. Ask for name → Load case from database
3. Ask for security ID → Verify identity
4. If verified → Present transaction details
5. Ask confirmation → Did you make this transaction?
6. Update database → Based on yes/no answer
7. Confirm action → End call

## 📝 Sample Test Data

| Customer | Security ID | Card | Amount | Location |
|----------|-------------|------|--------|----------|
| John Smith | 12345 | 4242 | $1,299.99 | Shanghai, China |
| Sarah Johnson | 67890 | 8765 | $2,499.50 | Moscow, Russia |
| Michael Chen | 54321 | 1234 | $599.00 | Seattle, USA |
| Emily Rodriguez | 98765 | 5678 | $3,750.00 | Dubai, UAE |
| David Park | 11111 | 9999 | $89.99 | Los Angeles, USA |

## 🎥 Next Steps

1. ✅ Implementation complete
2. ⏳ Test all three scenarios in browser
3. ⏳ Record demonstration video showing:
   - All three scenarios (safe, fraud, failed)
   - Database state before and after
   - Agent conversation flow
4. ⏳ Post on LinkedIn with:
   - Video demonstration
   - Description of Day 6 implementation
   - Mention: Building with Murf Falcon (fastest TTS API)
   - Hashtags: #MurfAIVoiceAgentsChallenge #10DaysofAIVoiceAgents
   - Tag: @Murf AI

## 📚 Documentation

- [Implementation Plan](../.gemini/antigravity/brain/e9a67688-2374-4c39-b75e-66bde092b91a/implementation_plan.md)
- [Walkthrough](../.gemini/antigravity/brain/e9a67688-2374-4c39-b75e-66bde092b91a/walkthrough.md)
- [Testing Guide](../TESTING_GUIDE.md)
