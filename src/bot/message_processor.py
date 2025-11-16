"""
Core message processing logic
"""
import time
from typing import Dict, Optional
from datetime import datetime
from src.llm.llm_orchestrator import llm_orchestrator
from src.safety.severity_detector import severity_detector
from src.safety.content_filter import content_filter
from src.utils.cache import cache
from src.utils.translator import translator
from src.database.db_manager import db_manager
from src.utils.logger import logger


class MessageProcessor:
    """Process incoming messages and generate responses"""
    
    def __init__(self):
        self.llm = llm_orchestrator
        self.severity = severity_detector
        self.filter = content_filter
    
    def process_message(self, phone_number: str, message_text: str) -> Dict:
        """
        Main message processing pipeline
        
        Returns:
            {
                "response": str,
                "severity": str,
                "requires_emergency": bool,
                "language": str,
                "llm_used": str
            }
        """
        start_time = time.time()
        
        try:
            # 1. Get or create user
            user_data = db_manager.get_or_create_user(phone_number)
            
            # 2. Detect language
            detected_lang = translator.detect_language(message_text)
            user_lang = user_data.get("preferred_language") or detected_lang
            
            # 3. Translate to English if needed
            message_in_english = message_text
            if user_lang != 'en':
                message_in_english = translator.translate(
                    message_text,
                    target_lang='en',
                    source_lang=user_lang
                )
            
            # 4. Content filtering
            filter_result = self.filter.check_message(message_in_english)
            if not filter_result["is_safe"]:
                response = filter_result["response"]
                # Translate back if needed
                if user_lang != 'en':
                    response = translator.translate(response, target_lang=user_lang)
                
                return {
                    "response": response,
                    "severity": "FILTERED",
                    "requires_emergency": False,
                    "language": user_lang,
                    "llm_used": "filter"
                }
            
            # 5. Severity detection
            severity_result = self.severity.detect(message_in_english)
            severity_level = severity_result["severity"]
            
            logger.info(f"Message severity: {severity_level}")
            
            # 6. Handle emergencies
            if severity_result.get("requires_emergency_services"):
                response = self._handle_emergency(severity_result, user_lang)
                
                # Save to database
                self._save_conversation(
                    phone_number=phone_number,
                    user_message=message_text,
                    bot_response=response,
                    severity_level=severity_level,
                    language=user_lang,
                    llm_used="emergency_protocol"
                )
                
                return {
                    "response": response,
                    "severity": severity_level,
                    "requires_emergency": True,
                    "language": user_lang,
                    "llm_used": "emergency_protocol"
                }
            
            # 7. Determine query type
            query_type = self._determine_query_type(message_in_english, severity_level)
            
            # 8. Get conversation history
            conversation_history = cache.get_conversation_history(phone_number)
            
            # 9. Generate response with LLM
            llm_result = self.llm.generate_response(
                user_message=message_in_english,
                conversation_history=conversation_history,
                query_type=query_type,
                language=user_lang
            )
            
            response = llm_result["response"]
            llm_used = llm_result["llm_used"]
            
            # 10. Add severity-specific information
            response = self._enhance_response(response, severity_result, user_lang)
            
            # 11. Filter response
            response = self.filter.filter_response(response)
            
            # 12. Translate back if needed
            if user_lang != 'en':
                response = translator.translate(response, target_lang=user_lang)
            
            # 13. Update conversation history
            cache.add_to_conversation(phone_number, "user", message_text)
            cache.add_to_conversation(phone_number, "assistant", response)
            
            # 14. Save to database
            self._save_conversation(
                phone_number=phone_number,
                user_message=message_text,
                bot_response=response,
                severity_level=severity_level,
                language=user_lang,
                llm_used=llm_used,
                query_type=query_type
            )
            
            # 15. Log metrics
            processing_time = int((time.time() - start_time) * 1000)
            logger.info(f"Message processed in {processing_time}ms using {llm_used}")
            
            return {
                "response": response,
                "severity": severity_level,
                "requires_emergency": False,
                "language": user_lang,
                "llm_used": llm_used,
                "processing_time_ms": processing_time
            }
        
        except Exception as e:
            logger.error(f"Error processing message: {e}", exc_info=True)
            return {
                "response": self._get_error_response(user_lang if 'user_lang' in locals() else 'en'),
                "severity": "ERROR",
                "requires_emergency": False,
                "language": user_lang if 'user_lang' in locals() else 'en',
                "llm_used": "error_handler"
            }
    
    def _handle_emergency(self, severity_result: Dict, language: str) -> str:
        """Handle emergency situations"""
        if severity_result["severity"] == "MENTAL_HEALTH_CRISIS":
            return self._get_crisis_response(language)
        else:
            return self._get_emergency_response(severity_result, language)
    
    def _get_emergency_response(self, severity_result: Dict, language: str) -> str:
        """Get emergency medical response"""
        response = f"""🚨 EMERGENCY - IMMEDIATE ACTION NEEDED 🚨

{severity_result.get('reasoning', 'Emergency situation detected')}

CALL EMERGENCY SERVICES NOW:
📞 112 (Universal emergency number)
📞 Or your local emergency number

IMMEDIATE ACTION:
{severity_result.get('immediate_action', 'Seek immediate medical attention')}

While waiting for help:
• Stay calm
• Do not move if there's injury
• Keep person comfortable
• Monitor breathing and consciousness

⚠️ Do not delay - call emergency services immediately!"""
        
        if language != 'en':
            response = translator.translate(response, target_lang=language)
        
        return response
    
    def _get_crisis_response(self, language: str) -> str:
        """Get mental health crisis response"""
        # Get hotlines for user's language/country
        country = self._get_country_from_language(language)
        hotlines = severity_detector.get_crisis_hotlines(country)
        
        hotline_text = "\n".join([
            f"📞 {h['name']}: {h.get('number', h.get('url', 'See website'))}"
            for h in hotlines[:3]
        ])
        
        response = f"""💚 You've reached out, and that takes courage. You are not alone.

🆘 CRISIS SUPPORT - IMMEDIATE HELP:

{hotline_text}

You are valuable. Your life matters. Please reach out to one of these services right now - they are there to help you.

If you are in immediate danger:
📞 Call emergency services (112 or your local number)

You deserve support. Please reach out. 💚

These services are:
✅ Confidential
✅ Free
✅ Available 24/7
✅ Staffed by trained counselors"""
        
        if language != 'en':
            response = translator.translate(response, target_lang=language)
        
        return response
    
    def _determine_query_type(self, message: str, severity: str) -> str:
        """Determine the type of health query"""
        message_lower = message.lower()
        
        if severity == "MENTAL_HEALTH_CRISIS":
            return "mental_health"
        
        if any(word in message_lower for word in ["anxiety", "depression", "stress", "mental", "worried", "scared"]):
            return "mental_health"
        
        if any(word in message_lower for word in ["pregnancy", "pregnant", "period", "menstrual", "breast", "postpartum"]):
            return "womens_health"
        
        if any(word in message_lower for word in ["emergency", "cpr", "choking", "bleeding", "burn", "first aid"]):
            return "first_aid"
        
        return "general"
    
    def _enhance_response(self, response: str, severity_result: Dict, language: str) -> str:
        """Add severity-specific enhancements to response"""
        severity = severity_result["severity"]
        
        if severity == "URGENT":
            urgent_note = "\n\n⚠️ URGENT: Please contact a healthcare provider within 24 hours."
            if language != 'en':
                urgent_note = translator.translate(urgent_note, target_lang=language)
            response = response + urgent_note
        
        return response
    
    def _get_country_from_language(self, language: str) -> str:
        """Map language to likely country"""
        lang_country_map = {
            'en': 'us',
            'es': 'mexico',
            'hi': 'india',
            'bn': 'india',
            'pt': 'brazil',
            'fr': 'france',
            'ar': 'saudi_arabia'
        }
        return lang_country_map.get(language, 'international')
    
    def _save_conversation(
        self,
        phone_number: str,
        user_message: str,
        bot_response: str,
        severity_level: str,
        language: str,
        llm_used: str,
        query_type: str = "general"
    ):
        """Save conversation to database"""
        try:
            conversation_data = {
                "phone_number": phone_number,
                "user_message": user_message,
                "bot_response": bot_response,
                "severity_level": severity_level,
                "language": language,
                "llm_used": llm_used,
                "message_type": query_type,
                "meta_data": {
                    "timestamp": datetime.utcnow().isoformat()
                }
            }
            
            db_manager.save_conversation(conversation_data)
        except Exception as e:
            logger.error(f"Error saving conversation: {e}")
    
    def _get_error_response(self, language: str) -> str:
        """Get error response"""
        response = """I apologize, but I'm experiencing technical difficulties right now.

For immediate health concerns:
🚨 Call emergency services: 112
📞 Contact your healthcare provider
🏥 Visit your nearest health facility

I'll be back online shortly to help with health information and guidance."""
        
        if language != 'en':
            response = translator.translate(response, target_lang=language)
        
        return response


# Global message processor
message_processor = MessageProcessor()