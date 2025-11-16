#!/bin/bash

# Script to start ngrok tunnel and get webhook URL for Twilio WhatsApp
# Default port 5001 (to avoid macOS AirPlay conflict)

PORT=${PORT:-5001}

# Check if ngrok is authenticated
if ! ngrok version >/dev/null 2>&1; then
    echo "❌ ngrok is not installed or not in PATH"
    echo "   Install: brew install ngrok/ngrok/ngrok"
    exit 1
fi

# Check for ngrok authtoken (ngrok config file location varies)
if [ ! -f "$HOME/.ngrok2/ngrok.yml" ] && [ ! -f "$HOME/Library/Application Support/ngrok/ngrok.yml" ]; then
    echo "⚠️  ngrok is not authenticated"
    echo ""
    echo "📝 To set up ngrok:"
    echo "   1. Sign up for free: https://dashboard.ngrok.com/signup"
    echo "   2. Get your authtoken: https://dashboard.ngrok.com/get-started/your-authtoken"
    echo "   3. Run: ngrok config add-authtoken YOUR_AUTHTOKEN"
    echo ""
    echo "   Example:"
    echo "   ngrok config add-authtoken 2abc123def456ghi789jkl012mno345pq"
    echo ""
    exit 1
fi

echo "🚀 Starting ngrok tunnel on port $PORT..."
echo ""

# Check if ngrok is already running
if pgrep -x "ngrok" > /dev/null; then
    echo "⚠️  ngrok is already running. Stopping it first..."
    pkill ngrok
    sleep 2
fi

# Start ngrok in background
ngrok http $PORT > /tmp/ngrok.log 2>&1 &
NGROK_PID=$!

echo "⏳ Waiting for ngrok to start..."
sleep 3

# Get the ngrok URL from the API
NGROK_URL=$(curl -s http://localhost:4040/api/tunnels | grep -o 'https://[^"]*\.ngrok[^"]*' | head -1)

if [ -z "$NGROK_URL" ]; then
    echo "❌ Could not get ngrok URL. Make sure ngrok is running."
    echo "   Try: ngrok http 5000"
    kill $NGROK_PID 2>/dev/null
    exit 1
fi

WEBHOOK_URL="${NGROK_URL}/webhook"

echo ""
echo "✅ ngrok tunnel is active!"
echo ""
echo "📋 Your Webhook URL:"
echo "   $WEBHOOK_URL"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "📝 Configure Twilio Sandbox:"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "1. Go to: https://console.twilio.com/us1/develop/sms/try-it-out/whatsapp-learn"
echo ""
echo "2. In the 'Sandbox Configuration' section, fill in:"
echo ""
echo "   When a message comes in:"
echo "   └─ $WEBHOOK_URL"
echo "   └─ Method: POST"
echo ""
echo "   Status callback URL: (optional - leave empty)"
echo ""
echo "3. Click 'Save'"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "📝 Update .env file:"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "   WEBHOOK_URL=$WEBHOOK_URL"
echo ""
echo "🔗 ngrok dashboard: http://localhost:4040"
echo ""
echo "⚠️  Important:"
echo "   • Keep this terminal open while testing"
echo "   • The ngrok URL changes each time you restart"
echo "   • Update Twilio settings if you restart ngrok"
echo ""
echo "Press Ctrl+C to stop ngrok"
echo ""

# Wait for user interrupt
trap "echo ''; echo '🛑 Stopping ngrok...'; kill $NGROK_PID 2>/dev/null; exit 0" INT TERM

# Keep script running
wait $NGROK_PID

