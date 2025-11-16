# API Keys Setup Guide

## Issue: Invalid API Keys

Your bot is returning error messages because the API keys in your `.env` file are invalid or not set correctly.

## Required API Keys

You need valid API keys for at least ONE of these:

### Option 1: Google Gemini (Recommended - Free Tier Available)
1. Go to: https://makersuite.google.com/app/apikey
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the API key
5. Update `.env`:
   ```
   GOOGLE_API_KEY=your_actual_api_key_here
   ```

### Option 2: OpenAI (Paid, but more reliable)
1. Go to: https://platform.openai.com/api-keys
2. Sign in or create account
3. Click "Create new secret key"
4. Copy the API key (you can only see it once!)
5. Update `.env`:
   ```
   OPENAI_API_KEY=your_actual_api_key_here
   ```

## Recommended: Use Both (Best Performance)

The bot uses:
- **Gemini** for general health queries (faster, cheaper)
- **OpenAI** for mental health and emergencies (more empathetic)

Set both for best results:
```
GOOGLE_API_KEY=your_gemini_key_here
OPENAI_API_KEY=your_openai_key_here
```

## Update .env File

1. Open your `.env` file:
   ```bash
   nano .env
   # or
   code .env
   ```

2. Replace the placeholder keys:
   ```
   # Before (WRONG):
   GOOGLE_API_KEY=your_google_api_key_here
   OPENAI_API_KEY=your_openai_api_key_here
   
   # After (CORRECT):
   GOOGLE_API_KEY=AIzaSyBxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
   OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
   ```

3. Save the file

4. **Restart Flask app** (important!):
   ```bash
   # Stop current Flask app
   pkill -f "python src/main.py"
   
   # Start again
   python src/main.py
   ```

## Verify API Keys Work

Test your API keys:

```bash
# Test Gemini (replace with your key)
python -c "import google.generativeai as genai; genai.configure(api_key='YOUR_KEY'); print('Gemini OK')"

# Test OpenAI (replace with your key)
python -c "from openai import OpenAI; client = OpenAI(api_key='YOUR_KEY'); print('OpenAI OK')"
```

## Free Tier Limits

### Google Gemini
- Free tier: 60 requests/minute
- Good for development and testing
- Get key: https://makersuite.google.com/app/apikey

### OpenAI
- Free tier: $5 credit (expires after 3 months)
- Pay-as-you-go after that
- Get key: https://platform.openai.com/api-keys

## Troubleshooting

### Still getting errors after updating keys?
1. ✅ Make sure you copied the FULL key (no spaces)
2. ✅ Restart Flask app after updating `.env`
3. ✅ Check for typos in the key
4. ✅ Verify key is active in provider dashboard
5. ✅ Check Flask logs: `tail -f /tmp/flask_app.log`

### Which key failed?
Check the logs:
```bash
tail -20 /tmp/flask_app.log | grep -E "Gemini|OpenAI|API"
```

Look for:
- `Gemini generation error: 400 API key not valid` → Fix Gemini key
- `OpenAI generation error` → Fix OpenAI key

### Using only one API key?
- The bot will fall back to the available one
- If both fail, it returns the error message you saw
- Best to have at least one working key

