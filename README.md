# 🏥 AI Health Assistant for Underserved Communities

> A production-ready WhatsApp bot providing multilingual health guidance, emergency support, and medical education to underserved communities worldwide.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

---

## 🌟 Overview

**AI Health Assistant** bridges the healthcare gap by providing free, accessible medical guidance via WhatsApp—the world's most popular messaging platform with 2+ billion users.

### Why WhatsApp?
- ✅ Works on 2G networks
- ✅ No app download needed
- ✅ Already familiar to users
- ✅ Supports voice, text, and images
- ✅ End-to-end encrypted

---

## 🎯 Key Features

### 🩺 **Medical Guidance**
- Symptom checker with RAG-powered knowledge base
- Evidence-based home care recommendations
- Multilingual support (9 languages)
- Severity detection and triage

### 🚑 **Emergency Support**
- Automatic emergency detection
- Step-by-step CPR instructions
- First aid protocols
- Country-specific emergency contacts

### 💚 **Mental Health**
- Crisis detection and intervention
- Coping strategies and techniques
- 24/7 crisis hotline numbers
- Empathetic, trauma-informed responses

### 👶 **Women's & Child Health**
- Pregnancy care and nutrition
- Postpartum support
- Menstrual health education
- Breast health guidance

---

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- Twilio account (free trial works)
- OpenAI API key
- Google Gemini API key
- ngrok (for local testing)

### Installation

1. **Clone and setup virtual environment**
   ```bash
   git clone <repository-url>
   cd health_assist
   source venv/bin/activate  # or: . venv/bin/activate
   pip install -r requirements.txt
   ```

2. **Configure environment variables**
   ```bash
   cp .env.example .env  # if .env.example exists
   # Edit .env and add your API keys
   ```

3. **Setup knowledge base**
   ```bash
   python scripts/setup_knowledge_base.py
   ```

4. **Start ngrok tunnel (for local testing)**
   ```bash
   ./scripts/start_ngrok.sh
   ```
   
   Or manually:
   ```bash
   ngrok http 5001  # Uses port 5001 by default (to avoid macOS AirPlay conflict)
   ```
   
   Copy the webhook URL (e.g., `https://xxxxx.ngrok.io/webhook`) and:
   - Update `WEBHOOK_URL` in your `.env` file
   - Set it in Twilio Console → Messaging → Settings → WhatsApp Sandbox Settings

5. **Run the application**
   ```bash
   python src/main.py
   ```
   
   Or use the run script:
   ```bash
   ./run.sh
   ```
   
   The app will start on `http://localhost:5001` (default port, configurable via `PORT` in `.env`)

6. **Test the bot**
   ```bash
   python scripts/test_bot.py
   ```

### Local Testing with ngrok

For local WhatsApp webhook testing, use ngrok to expose your Flask app:

**First-time setup:**
1. Sign up for free: https://dashboard.ngrok.com/signup
2. Get your authtoken: https://dashboard.ngrok.com/get-started/your-authtoken
3. Configure ngrok: `ngrok config add-authtoken YOUR_AUTHTOKEN`

See [NGROK_SETUP.md](NGROK_SETUP.md) for detailed instructions.

**Daily use:**
1. **Start ngrok** (in a separate terminal):
   ```bash
   ./scripts/start_ngrok.sh
   ```

2. **Get webhook URL**:
   ```bash
   ./scripts/get_webhook_url.sh
   ```

3. **Update Twilio settings**:
   - Go to [Twilio Console → WhatsApp Sandbox Settings](https://console.twilio.com/us1/develop/sms/try-it-out/whatsapp-learn)
   - Set "When a message comes in" to your ngrok webhook URL
   - Format: `https://xxxxx.ngrok.io/webhook`

4. **Test**:
   - Send a WhatsApp message to your Twilio sandbox number
   - Join the sandbox by sending the code provided in Twilio Console
   - Your bot should receive and respond to messages!

**Note**: The free ngrok URL changes each time you restart it. Update Twilio settings accordingly.

---

## 🏗️ Architecture