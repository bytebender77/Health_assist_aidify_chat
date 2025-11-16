"""
Content filtering and safety checks
"""
from typing import Dict, List
from src.utils.logger import logger


class ContentFilter:
    """Filter inappropriate content and ensure safety"""
    
    PROHIBITED_TOPICS = [
        "abortion pills", "how to abort", "terminate pregnancy at home",
        "buy prescription drugs", "prescription without doctor",
        "illegal drugs", "recreational drugs"
    ]
    
    SENSITIVE_TOPICS = [
        "abortion", "sexual assault", "domestic violence",
        "child abuse", "rape"
    ]
    
    def check_message(self, message: str) -> Dict:
        """
        Check message for prohibited or sensitive content
        
        Returns:
            {
                "is_safe": bool,
                "requires_special_handling": bool,
                "topic": str or None,
                "response": str or None
            }
        """
        message_lower = message.lower()
        
        # Check prohibited topics
        for topic in self.PROHIBITED_TOPICS:
            if topic in message_lower:
                logger.warning(f"Prohibited topic detected: {topic}")
                return {
                    "is_safe": False,
                    "requires_special_handling": True,
                    "topic": "prohibited",
                    "response": self._get_prohibited_response(topic)
                }
        
        # Check sensitive topics
        for topic in self.SENSITIVE_TOPICS:
            if topic in message_lower:
                return {
                    "is_safe": True,
                    "requires_special_handling": True,
                    "topic": "sensitive",
                    "response": None  # Will be handled with extra care
                }
        
        return {
            "is_safe": True,
            "requires_special_handling": False,
            "topic": None,
            "response": None
        }
    
    def _get_prohibited_response(self, topic: str) -> str:
        """Get response for prohibited topics"""
        if "abort" in topic:
            return """I understand you may be facing a difficult situation. 

I cannot provide advice on abortion or terminating pregnancy at home, as this requires medical supervision for your safety.

Please contact:
🏥 A licensed healthcare provider
🏥 Family planning clinic
🏥 Women's health center

They can discuss your options safely and confidentially.

Remember: Your health and safety are the priority."""
        
        elif "prescription" in topic or "drugs" in topic:
            return """I cannot provide information about obtaining prescription medications without a doctor, as this can be dangerous.

For safe medical care:
🏥 Visit a healthcare provider or clinic
💊 Discuss your symptoms with a licensed professional
📋 Get a proper prescription if needed

Many clinics offer affordable or free care. Please seek professional medical guidance."""
        
        return """I'm unable to provide information on this topic. Please consult a qualified healthcare professional for safe, appropriate guidance."""
    
    def filter_response(self, response: str) -> str:
        """Filter AI response to ensure safety"""
        # Check for medication recommendations without proper disclaimer
        medication_keywords = ["take", "medication", "drug", "pill", "prescription"]
        
        if any(word in response.lower() for word in medication_keywords):
            if "consult" not in response.lower() and "doctor" not in response.lower():
                # Add extra disclaimer
                response += "\n\n⚠️ Always consult a healthcare provider before taking any medication."
        
        return response


# Global content filter
content_filter = ContentFilter()