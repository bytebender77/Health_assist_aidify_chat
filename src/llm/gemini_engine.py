
"""
Google Gemini LLM Engine
"""
import google.generativeai as genai
from typing import List, Dict
from config.settings import settings
from src.utils.logger import logger


class GeminiEngine:
    """Google Gemini 2.0 Flash integration"""
    
    def __init__(self):
        genai.configure(api_key=settings.GOOGLE_API_KEY)
        
        # Configure model
        self.generation_config = {
            "temperature": settings.GEMINI_TEMPERATURE,
            "top_p": 0.95,
            "top_k": 40,
            "max_output_tokens": settings.GEMINI_MAX_TOKENS,
        }
        
        self.safety_settings = [
            {"category": "HARM_CATEGORY_HARASSMENT", "threshold": "BLOCK_NONE"},
            {"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_NONE"},
            {"category": "HARM_CATEGORY_SEXUALLY_EXPLICIT", "threshold": "BLOCK_NONE"},
            {"category": "HARM_CATEGORY_DANGEROUS_CONTENT", "threshold": "BLOCK_NONE"},
        ]
        
        self.model = genai.GenerativeModel(
            model_name=settings.GEMINI_MODEL,
            generation_config=self.generation_config,
            safety_settings=self.safety_settings
        )
        
        logger.info(f"Gemini engine initialized: {settings.GEMINI_MODEL}")
    
    def generate(self, messages: List[Dict[str, str]], system_prompt: str = None) -> str:
        """Generate response from Gemini"""
        try:
            # Build prompt
            full_prompt = ""
            
            if system_prompt:
                full_prompt += f"SYSTEM INSTRUCTIONS:\n{system_prompt}\n\n"
            
            # Add conversation history
            for msg in messages:
                role = msg["role"].upper()
                content = msg["content"]
                full_prompt += f"{role}: {content}\n\n"
            
            full_prompt += "ASSISTANT:"
            
            # Generate
            response = self.model.generate_content(full_prompt)
            
            return response.text.strip()
        
        except Exception as e:
            logger.error(f"Gemini generation error: {e}")
            return "I apologize, but I'm having trouble processing your request right now. For urgent health concerns, please contact a healthcare provider or emergency services."
    
    def generate_json(self, prompt: str) -> Dict:
        """Generate JSON response"""
        try:
            response = self.model.generate_content(prompt)
            import json
            return json.loads(response.text.strip())
        except Exception as e:
            logger.error(f"Gemini JSON generation error: {e}")
            return {}


# Global Gemini engine
gemini_engine = GeminiEngine()