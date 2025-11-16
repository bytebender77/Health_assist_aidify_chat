# Twilio WhatsApp Sandbox Setup Guide

## Quick Setup Steps

### 1. Start ngrok
```bash
./scripts/start_ngrok.sh
```

This will display your webhook URL (e.g., `https://xxxxx.ngrok.io/webhook`)

### 2. Configure Twilio Sandbox

1. **Go to Twilio Sandbox Settings:**
   - [Direct Link](https://console.twilio.com/us1/develop/sms/try-it-out/whatsapp-learn)
   - Or: Twilio Console → Messaging → Try it out → Send a WhatsApp message

2. **In "Sandbox Configuration" section:**

   **When a message comes in:**
   - URL: `https://xxxxx.ngrok.io/webhook` (copy from ngrok output)
   - Method: **POST** ✅

   **Status callback URL:**
   - Leave empty (optional)
   - Or use same URL with `/status` endpoint if you implement status callbacks

3. **Click "Save"**

### 3. Join WhatsApp Sandbox

1. In Twilio Console, find the WhatsApp sandbox number (usually `+14155238886`)
2. Find the join code (e.g., `join abc-xyz`)
3. Send this code to the Twilio sandbox number from your WhatsApp
4. You'll receive a confirmation message

### 4. Test Your Bot

1. Make sure your Flask app is running:
   ```bash
   python src/main.py
   ```

2. Send a WhatsApp message to the Twilio sandbox number
3. Your bot should respond!

## Troubleshooting

### Webhook not receiving messages?
- ✅ Check ngrok is running: `./scripts/get_webhook_url.sh`
- ✅ Verify webhook URL in Twilio matches your current ngrok URL
- ✅ Check Flask app is running on port 5000
- ✅ Verify your `.env` file has correct `TWILIO_ACCOUNT_SID` and `TWILIO_AUTH_TOKEN`

### ngrok URL changed?
- Free ngrok URLs change when you restart ngrok
- Update both:
  1. `.env` file: `WEBHOOK_URL=https://new-url.ngrok.io/webhook`
  2. Twilio Sandbox settings with the new URL

### Status callback URL?
- This is optional for basic functionality
- Only needed if you want to track message delivery status
- Format: `https://xxxxx.ngrok.io/status` (if you implement this endpoint)

## Production Deployment

For production, you'll need:
1. A fixed domain (no ngrok)
2. WhatsApp Business API approval from Meta
3. A verified Twilio phone number for WhatsApp

See Twilio docs: https://www.twilio.com/docs/whatsapp/tutorial/connect-number-business-profile

