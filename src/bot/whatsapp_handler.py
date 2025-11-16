"""
WhatsApp/Twilio integration
"""
from flask import request, Response
from twilio.rest import Client
from twilio.twiml.messaging_response import MessagingResponse
from config.settings import settings
from src.bot.message_processor import message_processor
from src.utils.logger import logger


class WhatsAppHandler:
    """Handle WhatsApp messages via Twilio"""
    
    def __init__(self):
        self.client = Client(
            settings.TWILIO_ACCOUNT_SID,
            settings.TWILIO_AUTH_TOKEN
        )
        self.whatsapp_number = settings.TWILIO_WHATSAPP_NUMBER
        logger.info("WhatsApp handler initialized")
    
    def handle_incoming_message(self) -> Response:
        """Handle incoming WhatsApp message from Twilio webhook"""
        try:
            # Get message data
            incoming_msg = request.values.get('Body', '').strip()
            from_number = request.values.get('From', '')
            
            logger.info(f"Received message from {from_number}: {incoming_msg[:50]}...")
            
            # Handle empty message
            if not incoming_msg:
                return self._create_response("Please send a message describing your health concern.")
            
            # Handle menu commands
            if incoming_msg.lower() in ['menu', 'help', 'start']:
                return self._send_menu(from_number)
            
            # Process message
            result = message_processor.process_message(from_number, incoming_msg)
            
            # Send response
            response_text = result["response"]
            
            # Split long messages (WhatsApp limit ~1600 chars)
            if len(response_text) > 1500:
                parts = self._split_message(response_text)
                for part in parts:
                    self._send_message(from_number, part)
                return Response("OK", status=200)
            else:
                return self._create_response(response_text)
        
        except Exception as e:
            logger.error(f"Error handling WhatsApp message: {e}", exc_info=True)
            return self._create_response(
                "I apologize, but I encountered an error. Please try again or contact emergency services if urgent."
            )
    
    def _create_response(self, message: str) -> Response:
        """Create Twilio response"""
        resp = MessagingResponse()
        resp.message(message)
        return Response(str(resp), mimetype='application/xml')
    
    def _send_message(self, to_number: str, message: str):
        """Send message via Twilio"""
        try:
            self.client.messages.create(
                body=message,
                from_=self.whatsapp_number,
                to=to_number
            )
            logger.info(f"Message sent to {to_number}")
        except Exception as e:
            logger.error(f"Error sending message: {e}")
    
    def _send_menu(self, to_number: str) -> Response:
        """Send main menu"""
        menu = """👋 Welcome to AI Health Assistant!

I can help you with:

🩺 Symptom Checker
Share your symptoms and I'll provide guidance

🚑 First Aid & Emergencies
CPR, choking, burns, and more

💚 Mental Health Support
Coping strategies and crisis resources

👶 Women's & Child Health
Pregnancy, menstrual health, childcare

🌍 Available in multiple languages
Just type in your language!

📝 Simply describe your health concern or question, and I'll help.

⚠️ For emergencies, call 112 immediately!

How can I help you today?"""
        
        return self._create_response(menu)
    
    def _split_message(self, message: str, max_length: int = 1500) -> list:
        """Split long message into parts"""
        if len(message) <= max_length:
            return [message]
        
        parts = []
        current_part = ""
        
        # Split by paragraphs
        paragraphs = message.split('\n\n')
        
        for para in paragraphs:
            if len(current_part) + len(para) + 2 <= max_length:
                current_part += para + '\n\n'
            else:
                if current_part:
                    parts.append(current_part.strip())
                current_part = para + '\n\n'
        
        if current_part:
            parts.append(current_part.strip())
        
        # Add continuation indicators
        for i in range(len(parts)):
            if i < len(parts) - 1:
                parts[i] += f"\n\n📄 (continued {i+1}/{len(parts)})"
        
        return parts


# Global WhatsApp handler
whatsapp_handler = WhatsAppHandler()