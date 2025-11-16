"""
OpenAI GPT-4o Mini Engine
"""
from openai import OpenAI
from typing import List, Dict
from config.settings import settings
from src.utils.logger import logger


class OpenAIEngine:
    """OpenAI GPT-4o Mini integration"""
    
    def __init__(self):
        self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
        logger.info(f"OpenAI engine initialized: {settings.OPENAI_MODEL}")
    
    def generate(self, messages: List[Dict[str, str]], system_prompt: str = None) -> str:
        """Generate response from OpenAI"""
        try:
            # Build messages
            api_messages = []
            
            if system_prompt:
                api_messages.append({
                    "role": "system",
                    "content": system_prompt
                })
            
            api_messages.extend(messages)
            
            # Generate
            response = self.client.chat.completions.create(
                model=settings.OPENAI_MODEL,
                messages=api_messages,
                temperature=settings.OPENAI_TEMPERATURE,
                max_tokens=settings.OPENAI_MAX_TOKENS
            )
            
            return response.choices[0].message.content.strip()
        
        except Exception as e:
            logger.error(f"OpenAI generation error: {e}")
            return "I apologize, but I'm having trouble processing your request right now. For urgent health concerns, please contact a healthcare provider or emergency services."
    
    def generate_json(self, messages: List[Dict[str, str]], system_prompt: str = None) -> Dict:
        """Generate JSON response"""
        try:
            api_messages = []
            
            if system_prompt:
                api_messages.append({
                    "role": "system",
                    "content": system_prompt
                })
            
            api_messages.extend(messages)
            
            response = self.client.chat.completions.create(
                model=settings.OPENAI_MODEL,
                messages=api_messages,
                temperature=0.1,
                response_format={"type": "json_object"}
            )
            
            import json
            return json.loads(response.choices[0].message.content)
        
        except Exception as e:
            logger.error(f"OpenAI JSON generation error: {e}")
            return {}


# Global OpenAI engine
openai_engine = OpenAIEngine()