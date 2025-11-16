"""
Severity Detection and Emergency Classification
"""
import json
from typing import Dict, List
from config.prompts import SEVERITY_DETECTION_PROMPT
from src.llm.openai_engine import openai_engine
from src.utils.logger import logger


class SeverityDetector:
    """Detect severity of health queries and identify emergencies"""
    
    EMERGENCY_KEYWORDS = [
        # Life-threatening
        "chest pain", "heart attack", "can't breathe", "difficulty breathing",
        "choking", "unconscious", "unresponsive", "severe bleeding",
        "heavy bleeding", "stroke", "seizure", "convulsion",
        
        # Mental health crisis
        "suicide", "kill myself", "want to die", "end my life",
        "self harm", "hurt myself", "overdose",
        
        # Severe symptoms
        "severe pain", "extreme pain", "unbearable pain",
        "can't move", "paralyzed", "vision loss", "blind",
        "severe burn", "poisoning", "poison",
        
        # Pregnancy emergencies
        "severe bleeding pregnant", "baby not moving", "severe abdominal pain pregnant"
    ]
    
    URGENT_KEYWORDS = [
        "high fever", "persistent vomiting", "severe headache",
        "sudden swelling", "severe abdominal pain", "blood in stool",
        "blood in urine", "severe diarrhea", "dehydrated"
    ]
    
    MENTAL_HEALTH_CRISIS_KEYWORDS = [
        "suicide", "suicidal", "kill myself", "want to die",
        "end it all", "no reason to live", "better off dead",
        "self harm", "cut myself", "hurt myself"
    ]
    
    def detect(self, message: str) -> Dict:
        """
        Detect severity level of health query
        
        Returns:
            {
                "severity": "EMERGENCY|URGENT|MODERATE|MILD|MENTAL_HEALTH_CRISIS",
                "reasoning": "explanation",
                "immediate_action": "what to do",
                "requires_emergency_services": bool
            }
        """
        message_lower = message.lower()
        
        # Quick keyword check for emergencies
        if self._is_emergency(message_lower):
            return self._emergency_response(message)
        
        if self._is_mental_health_crisis(message_lower):
            return self._mental_health_crisis_response()
        
        if self._is_urgent(message_lower):
            return self._urgent_response()
        
        # Use LLM for nuanced detection
        try:
            result = self._llm_severity_detection(message)
            return result
        except Exception as e:
            logger.error(f"LLM severity detection failed: {e}")
            # Default to moderate if unsure
            return {
                "severity": "MODERATE",
                "reasoning": "Unable to fully assess severity",
                "immediate_action": "Monitor symptoms and seek medical advice if they worsen",
                "requires_emergency_services": False
            }
    
    def _is_emergency(self, message: str) -> bool:
        """Quick check for emergency keywords"""
        return any(keyword in message for keyword in self.EMERGENCY_KEYWORDS)
    
    def _is_urgent(self, message: str) -> bool:
        """Check for urgent keywords"""
        return any(keyword in message for keyword in self.URGENT_KEYWORDS)
    
    def _is_mental_health_crisis(self, message: str) -> bool:
        """Check for mental health crisis"""
        return any(keyword in message for keyword in self.MENTAL_HEALTH_CRISIS_KEYWORDS)
    
    def _emergency_response(self, message: str) -> Dict:
        """Response for emergency situations"""
        logger.warning(f"EMERGENCY DETECTED: {message[:100]}")
        
        return {
            "severity": "EMERGENCY",
            "reasoning": "Life-threatening symptoms detected",
            "immediate_action": "CALL EMERGENCY SERVICES IMMEDIATELY (112 or your local emergency number)",
            "requires_emergency_services": True,
            "keywords_found": [kw for kw in self.EMERGENCY_KEYWORDS if kw in message.lower()]
        }
    
    def _mental_health_crisis_response(self) -> Dict:
        """Response for mental health crisis"""
        logger.warning("MENTAL HEALTH CRISIS DETECTED")
        
        return {
            "severity": "MENTAL_HEALTH_CRISIS",
            "reasoning": "Mental health crisis or suicide ideation detected",
            "immediate_action": "Please reach out to a crisis hotline immediately. You are not alone.",
            "requires_emergency_services": True,
            "is_crisis": True
        }
    
    def _urgent_response(self) -> Dict:
        """Response for urgent situations"""
        return {
            "severity": "URGENT",
            "reasoning": "Serious symptoms that need prompt medical attention",
            "immediate_action": "Contact a healthcare provider within 24 hours or visit urgent care",
            "requires_emergency_services": False
        }
    
    def _llm_severity_detection(self, message: str) -> Dict:
        """Use LLM for nuanced severity detection"""
        prompt = SEVERITY_DETECTION_PROMPT.format(query=message)
        
        messages = [
            {
                "role": "system",
                "content": "You are a medical triage assistant. Respond ONLY with valid JSON."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
        
        result = openai_engine.generate_json(messages)
        
        # Add emergency flag
        result["requires_emergency_services"] = result.get("severity") in ["EMERGENCY", "MENTAL_HEALTH_CRISIS"]
        
        return result
    
    def get_emergency_contacts(self, country: str = "international") -> Dict:
        """Get emergency contacts for country"""
        import json
        from pathlib import Path
        
        try:
            with open(Path("data/emergency_contacts/hotlines.json"), 'r') as f:
                data = json.load(f)
            
            # Get country-specific or universal
            emergency = data.get("emergency_services", {})
            country_data = emergency.get("by_country", {}).get(country.lower(), {})
            
            if not country_data:
                return {
                    "emergency": emergency.get("universal", {}).get("number", "112"),
                    "note": "Universal emergency number"
                }
            
            return country_data
        
        except Exception as e:
            logger.error(f"Error loading emergency contacts: {e}")
            return {"emergency": "112", "note": "Universal emergency number"}
    
    def get_crisis_hotlines(self, country: str = "international") -> List[Dict]:
        """Get mental health crisis hotlines"""
        import json
        from pathlib import Path
        
        try:
            with open(Path("data/emergency_contacts/hotlines.json"), 'r') as f:
                data = json.load(f)
            
            crisis = data.get("mental_health_crisis", {})
            country_hotlines = crisis.get(country.lower(), [])
            
            if not country_hotlines:
                return [{
                    "name": "IASP Crisis Centers",
                    "resource": "Find your local crisis center",
                    "url": "https://www.iasp.info/resources/Crisis_Centres/"
                }]
            
            return country_hotlines
        
        except Exception as e:
            logger.error(f"Error loading crisis hotlines: {e}")
            return []


# Global severity detector
severity_detector = SeverityDetector()