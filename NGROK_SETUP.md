# ngrok Setup Guide

## Why ngrok?

ngrok creates a secure tunnel from the internet to your local Flask app, allowing Twilio WhatsApp to send webhooks to your local development server.

## Quick Setup

### Step 1: Sign Up (Free)

1. Go to: https://dashboard.ngrok.com/signup
2. Sign up for a free account (email or GitHub)
3. Verify your email if required

### Step 2: Get Your Authtoken

1. After signing in, go to: https://dashboard.ngrok.com/get-started/your-authtoken
2. Copy your authtoken (looks like: `2abc123def456ghi789jkl012mno345pq`)

### Step 3: Configure ngrok

Run this command in your terminal (replace with your actual authtoken):

```bash
ngrok config add-authtoken YOUR_AUTHTOKEN_HERE
```

**Example:**
```bash
ngrok config add-authtoken 2abc123def456ghi789jkl012mno345pq
```

You should see:
```
Authtoken saved to configuration file: /Users/yourusername/.ngrok2/ngrok.yml
```

### Step 4: Test ngrok

```bash
ngrok http 5001
```

You should see a web interface showing your public URL (e.g., `https://xxxxx.ngrok.io`)

## Using with the Bot

1. **Start Flask app:**
   ```bash
   python src/main.py
   ```

2. **In a separate terminal, start ngrok:**
   ```bash
   ./scripts/start_ngrok.sh
   ```
   
   Or manually:
   ```bash
   ngrok http 5001
   ```

3. **Copy the webhook URL:**
   - From the ngrok terminal output, copy the `https://xxxxx.ngrok.io` URL
   - Add `/webhook` to it: `https://xxxxx.ngrok.io/webhook`

4. **Update Twilio:**
   - Go to: https://console.twilio.com/us1/develop/sms/try-it-out/whatsapp-learn
   - In "Sandbox Configuration", set "When a message comes in" to your ngrok webhook URL
   - Method: POST
   - Click "Save"

5. **Test:**
   - Send a WhatsApp message to your Twilio sandbox number
   - Your bot should respond!

## Troubleshooting

### "authentication failed" error
- Make sure you've run: `ngrok config add-authtoken YOUR_AUTHTOKEN`
- Verify your authtoken is correct
- Check: `ngrok config check`

### ngrok URL changes each time
- Free ngrok accounts get a new URL each restart
- For a fixed URL, upgrade to ngrok paid plan (or update Twilio settings each time)

### Can't access localhost
- Make sure Flask app is running on the port you're tunneling (default: 5001)
- Check: `curl http://localhost:5001/`

### Port conflicts
- If port 5001 is in use, update `PORT` in your `.env` file
- Make sure ngrok is tunneling to the same port Flask is using

## Alternative: Cloudflared (Free, No Signup)

If you don't want to sign up for ngrok, you can use Cloudflared (free, no account needed):

```bash
brew install cloudflare/cloudflare/cloudflared
cloudflared tunnel --url http://localhost:5001
```

Then update Twilio with the Cloudflared URL (also changes each restart).

