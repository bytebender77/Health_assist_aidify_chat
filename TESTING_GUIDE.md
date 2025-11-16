# Testing Your WhatsApp Bot

## ✅ Checklist

- [x] Flask app running on port 5001
- [x] ngrok tunnel active
- [x] `.env` file updated with webhook URL
- [ ] Twilio Sandbox configured (YOU NEED TO DO THIS)
- [ ] WhatsApp sandbox joined
- [ ] Test message sent

## Step-by-Step Testing

### 1. Configure Twilio Sandbox

1. Go to: https://console.twilio.com/us1/develop/sms/try-it-out/whatsapp-learn
2. Scroll to "Sandbox Configuration"
3. In "When a message comes in":
   - URL: `https://unrecognizing-bree-overprolixly.ngrok-free.dev/webhook`
   - Method: `POST`
4. Leave "Status callback URL" empty
5. Click **Save**

### 2. Join WhatsApp Sandbox

1. In the Twilio Console, find your sandbox number (usually `+14155238886`)
2. Find the join code (e.g., `join abc-xyz`)
3. Open WhatsApp on your phone
4. Send the join code to the Twilio sandbox number
5. You'll receive a confirmation message

### 3. Test Your Bot

**Test 1: Menu/Help**
```
Send: menu
Expected: Welcome message with options
```

**Test 2: General Health Query**
```
Send: I have a fever and headache
Expected: Health guidance response
```

**Test 3: Emergency Detection**
```
Send: I'm having severe chest pain and can't breathe
Expected: Emergency response with instructions to call 112
```

**Test 4: Mental Health**
```
Send: I've been feeling very anxious
Expected: Mental health support response
```

## Troubleshooting

### Bot not responding?
1. ✅ Check Flask app is running: `curl http://localhost:5001/`
2. ✅ Check ngrok is running: `curl http://localhost:4040/api/tunnels`
3. ✅ Verify webhook URL in Twilio matches your current ngrok URL
4. ✅ Check Flask logs for incoming requests

### Webhook not receiving messages?
- Verify Twilio webhook URL is correct (with `/webhook` at the end)
- Check ngrok tunnel is active (the URL changes each restart)
- Make sure you joined the WhatsApp sandbox
- Check Flask app logs for errors

### Messages not processing?
- Check your API keys in `.env` (OpenAI, Gemini)
- Verify database is accessible
- Check Redis is running (or using in-memory fallback)
- Look at Flask app error logs

## Monitoring

### Check Flask logs
```bash
# If running in background, check log file
tail -f /tmp/flask_app.log

# Or if running in foreground, logs appear in terminal
```

### Check ngrok dashboard
Open: http://localhost:4040

Shows:
- All incoming requests
- Request/response details
- Webhook calls from Twilio

### Test webhook directly
```bash
curl -X POST http://localhost:5001/webhook \
  -d "From=whatsapp:+1234567890" \
  -d "Body=test message"
```

## Next Steps

Once everything works:
1. Test all message types (general, emergency, mental health)
2. Test in different languages
3. Verify database saves conversations
4. Check health endpoint: `curl http://localhost:5001/health`
5. Monitor performance and response times

## Production Deployment

For production:
1. Deploy Flask app to a cloud service (Heroku, AWS, Railway, etc.)
2. Use a fixed domain (not ngrok)
3. Get WhatsApp Business API approval from Meta
4. Use a verified Twilio phone number
5. Set up monitoring and error tracking (Sentry)

