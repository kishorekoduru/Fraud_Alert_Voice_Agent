# Day 6 Fraud Alert Agent - Quick Testing Guide

## Sample Test Cases

Use these customer names and security identifiers for testing:

| Customer Name | Security ID | Card | Amount | Expected Scenario |
|--------------|-------------|------|--------|-------------------|
| John Smith | 12345 | 4242 | $1,299.99 | Good for "confirmed_safe" |
| Sarah Johnson | 67890 | 8765 | $2,499.50 | Good for "confirmed_fraud" |
| Michael Chen | 54321 | 1234 | $599.00 | Good for any scenario |
| Emily Rodriguez | 98765 | 5678 | $3,750.00 | Good for any scenario |
| David Park | 11111 | 9999 | $89.99 | Good for any scenario |

## Testing Scenarios

### Scenario 1: Confirmed Safe ✅
1. Say: "John Smith" when asked for name
2. Say: "12345" when asked for security identifier
3. Say: "Yes" when asked if you made the transaction
4. Expected: Agent confirms transaction is safe

### Scenario 2: Confirmed Fraud 🚨
1. Say: "Sarah Johnson" when asked for name
2. Say: "67890" when asked for security identifier
3. Say: "No" when asked if you made the transaction
4. Expected: Agent confirms card blocked and dispute raised

### Scenario 3: Verification Failed ❌
1. Say: "Michael Chen" when asked for name
2. Say: "99999" (WRONG CODE - correct is 54321)
3. Expected: Agent politely ends call without revealing transaction

## Commands

```bash
# View all fraud cases
cd backend
uv run python view_cases.py

# Reset a case for re-testing
uv run python view_cases.py reset "John Smith"

# Start the application
cd ..
./start_app.sh
```

## Conversation Flow

1. **Agent greets** → Introduces as fraud department
2. **Ask for name** → You provide customer name
3. **Agent loads case** → From database
4. **Ask for security ID** → You provide 5-digit code
5. **Agent verifies** → Checks against database
   - ✅ If correct → Presents transaction details
   - ❌ If wrong → Ends call politely
6. **Ask confirmation** → Did you make this transaction?
7. **You answer** → Yes or No
8. **Agent updates** → Database status and confirms action
9. **Agent closes** → Thanks and ends call
