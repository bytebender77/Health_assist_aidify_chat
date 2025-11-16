#!/bin/bash

# Quick script to get the current ngrok webhook URL

NGROK_URL=$(curl -s http://localhost:4040/api/tunnels 2>/dev/null | grep -o 'https://[^"]*\.ngrok[^"]*' | head -1)

if [ -z "$NGROK_URL" ]; then
    echo "❌ ngrok is not running or not accessible"
    echo "   Start it with: ./scripts/start_ngrok.sh"
    exit 1
fi

WEBHOOK_URL="${NGROK_URL}/webhook"

echo "🔗 Current ngrok Webhook URL:"
echo "   $WEBHOOK_URL"
echo ""
echo "📋 To update your .env file:"
echo "   WEBHOOK_URL=$WEBHOOK_URL"

