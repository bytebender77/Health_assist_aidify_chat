# Troubleshooting: Bot Not Responding on WhatsApp

## ✅ Current Status:
- Flask app is running on port 5001
- ngrok tunnel is active: `https://unrecognizing-bree-overprolixly.ngrok-free.dev`
- Webhook endpoint is responding correctly
- Using OpenAI (not Gemini)

## Common Issues:

### 1. Twilio Webhook URL Not Updated

**Problem:** Twilio console still has old ngrok URL

**Fix:**
1. Go to: https://console.twilio.com/us1/develop/sms/try-it-out/whatsapp-learn
2. Check your current webhook URL
3. Update to: `https://unrecognizing-bree-overprolixly.ngrok-free.dev/webhook`
4. Make sure Method is: **POST**
5. Click **Save**

### 2. ngrok URL Changed

**Problem:** ngrok free tier gives new URL each restart

**Fix:**
- Check current ngrok URL: `curl http://localhost:4040/api/tunnels`
- Update Twilio console with new URL
- Or run ngrok in foreground to keep same URL

### 3. WhatsApp Sandbox Not Joined

**Problem:** You haven't joined the sandbox

**Fix:**
1. Find the join code in Twilio Console
2. Send that code to the sandbox number via WhatsApp
3. Wait for confirmation message

### 4. Check if Twilio is Reaching Your Webhook

**Test:**
```bash
# Check Flask logs for incoming requests
tail -f /tmp/flask_app.log | grep -E "Webhook|Received|POST"

# Check ngrok dashboard
open http://localhost:4040
```

If you see requests in ngrok but not in Flask logs → Flask app issue
If you see nothing in ngrok → Twilio not configured correctly

### 5. OpenAI API Key Issue

**Problem:** OpenAI API key invalid or no credits

**Check:**
```bash
# Check if key is set
grep OPENAI_API_KEY .env

# Test OpenAI key
python -c "from openai import OpenAI; from config.settings import settings; client = OpenAI(api_key=settings.OPENAI_API_KEY); print('Key works')"
```

**Fix:**
- Get new key: https://platform.openai.com/api-keys
- Update `.env` file
- Restart Flask app

## Quick Diagnostic Commands:

```bash
# 1. Check Flask app is running
ps aux | grep "python src/main.py"

# 2. Check ngrok is running
ps aux | grep ngrok

# 3. Test webhook locally
curl -X POST http://localhost:5001/webhook \
  -d "From=whatsapp:+1234567890" \
  -d "Body=test"

# 4. Check current ngrok URL
curl http://localhost:4040/api/tunnels | python -m json.tool

# 5. Watch Flask logs in real-time
tail -f /tmp/flask_app.log

# 6. Watch ngrok requests
open http://localhost:4040
```

## Next Steps:

1. **Verify Twilio webhook URL** matches current ngrok URL
2. **Send a test message** via WhatsApp
3. **Watch logs**: `tail -f /tmp/flask_app.log`
4. **Check ngrok dashboard**: http://localhost:4040

## Expected Behavior:

When you send a WhatsApp message:
1. You should see request in ngrok dashboard (http://localhost:4040)
2. Flask log should show: "Webhook received" and "Received message from..."
3. Flask log should show: "Generated response using openai"
4. You should receive response on WhatsApp

If any step fails, check the corresponding section above.

