"""
LLM Orchestrator - Routes between Gemini and OpenAI
"""
from typing import List, Dict
from src.llm.gemini_engine import gemini_engine
from src.llm.openai_engine import openai_engine
from src.rag.knowledge_base import knowledge_base
from config.prompts import (
    MEDICAL_SYSTEM_PROMPT,
    MENTAL_HEALTH_PROMPT,
    WOMENS_HEALTH_PROMPT,
    FIRST_AID_PROMPT
)
from src.utils.logger import logger


class LLMOrchestrator:
    """Intelligently route between Gemini and OpenAI based on query type"""
    
    def __init__(self):
        self.gemini = gemini_engine
        self.openai = openai_engine
    
    def generate_response(
        self,
        user_message: str,
        conversation_history: List[Dict[str, str]] = None,
        query_type: str = "general",
        language: str = "en"
    ) -> Dict:
        """
        Generate response using appropriate LLM
        
        Strategy:
        - Gemini: General health queries, symptom checking, education
        - OpenAI: Mental health, sensitive topics, emergency detection
        """
        conversation_history = conversation_history or []
        
        # Get relevant context from knowledge base
        context = knowledge_base.get_relevant_context(user_message, query_type)
        
        # Choose LLM based on query type
        use_openai = self._should_use_openai(query_type, user_message)
        llm_name = "openai" if use_openai else "gemini"
        
        # Select system prompt
        system_prompt = self._get_system_prompt(query_type, context)
        
        # Build messages
        messages = conversation_history.copy()
        messages.append({
            "role": "user",
            "content": user_message
        })
        
        # Generate response
        try:
            if use_openai:
                response_text = self.openai.generate(messages, system_prompt)
            else:
                # Fallback to OpenAI if Gemini fails
                try:
                    response_text = self.gemini.generate(messages, system_prompt)
                except Exception as gemini_error:
                    logger.warning(f"Gemini failed, falling back to OpenAI: {gemini_error}")
                    response_text = self.openai.generate(messages, system_prompt)
                    llm_name = "openai"
            
            # Add disclaimer
            response_text = self._add_disclaimer(response_text, query_type)
            
            logger.info(f"Generated response using {llm_name}")
            
            return {
                "response": response_text,
                "llm_used": llm_name,
                "has_context": bool(context)
            }
        
        except Exception as e:
            logger.error(f"LLM orchestration error: {e}")
            # Try OpenAI if we haven't already
            if not use_openai:
                try:
                    logger.info("Attempting fallback to OpenAI...")
                    response_text = self.openai.generate(messages, system_prompt)
                    response_text = self._add_disclaimer(response_text, query_type)
                    return {
                        "response": response_text,
                        "llm_used": "openai_fallback",
                        "has_context": bool(context)
                    }
                except Exception as openai_error:
                    logger.error(f"OpenAI fallback also failed: {openai_error}")
            
            return {
                "response": self._get_fallback_response(),
                "llm_used": "fallback",
                "error": str(e)
            }
    
    def _should_use_openai(self, query_type: str, message: str) -> bool:
        """Determine which LLM to use"""
        # For now, always use OpenAI (user preference)
        # Can be changed later to use Gemini for general queries
        return True
        
        # Original logic (commented out for OpenAI-only mode):
        # sensitive_keywords = [
        #     "suicide", "depression", "anxiety", "self-harm", "abuse",
        #     "assault", "trauma", "ptsd", "panic"
        # ]
        # if query_type in ["mental_health", "emergency"]:
        #     return True
        # if any(keyword in message.lower() for keyword in sensitive_keywords):
        #     return True
        # return False
    
    def _get_system_prompt(self, query_type: str, context: str = "") -> str:
        """Get appropriate system prompt"""
        base_prompts = {
            "general": MEDICAL_SYSTEM_PROMPT,
            "mental_health": MENTAL_HEALTH_PROMPT,
            "womens_health": WOMENS_HEALTH_PROMPT,
            "first_aid": FIRST_AID_PROMPT,
            "emergency": FIRST_AID_PROMPT
        }
        
        prompt = base_prompts.get(query_type, MEDICAL_SYSTEM_PROMPT)
        
        # Add context if available
        if context:
            prompt += f"\n\n{context}"
        
        return prompt
    
    def _add_disclaimer(self, response: str, query_type: str) -> str:
        """Add appropriate disclaimer"""
        if "⚠️" in response or "DISCLAIMER" in response.upper():
            return response
        
        disclaimers = {
            "emergency": "\n\n🚨 If this is an emergency, call emergency services immediately.",
            "mental_health": "\n\n💚 You matter. If you're in crisis, please reach out to a crisis hotline or emergency services.",
            "general": "\n\n⚠️ This is educational information only, not medical advice. Consult a healthcare provider for personalized care."
        }
        
        disclaimer = disclaimers.get(query_type, disclaimers["general"])
        return response + disclaimer
    
    def _get_fallback_response(self) -> str:
        """Fallback response when LLMs fail"""
        return """I apologize, but I'm experiencing technical difficulties right now.

For immediate health concerns:
🚨 Call your local emergency number
📞 Contact your healthcare provider
🏥 Visit nearest health facility

I'll be back online soon to help with health education and guidance."""


# Global orchestrator
llm_orchestrator = LLMOrchestrator()