"""
Translation utilities
"""
from typing import Optional
from langdetect import detect
from deep_translator import GoogleTranslator
from config.settings import settings
from src.utils.logger import logger


class TranslationService:
    """Handle multilingual translation"""
    
    SUPPORTED_LANGUAGES = {
        'en': 'English',
        'es': 'Spanish',
        'hi': 'Hindi',
        'bn': 'Bengali',
        'pt': 'Portuguese',
        'ar': 'Arabic',
        'fr': 'French',
        'sw': 'Swahili',
        'zh-cn': 'Chinese (Simplified)'
    }
    
    def __init__(self):
        pass
    
    def detect_language(self, text: str) -> str:
        """Detect language of text"""
        try:
            lang = detect(text)
            return lang if lang in self.SUPPORTED_LANGUAGES else 'en'
        except Exception as e:
            logger.error(f"Language detection error: {e}")
            return 'en'
    
    def translate(self, text: str, target_lang: str, source_lang: str = 'en') -> str:
        """Translate text to target language"""
        if not settings.ENABLE_TRANSLATION:
            return text
        
        if target_lang == source_lang:
            return text
        
        try:
            # Map lang codes if needed (deep-translator uses 'zh-CN' instead of 'zh-cn')
            target_lang_mapped = target_lang.replace('zh-cn', 'zh-CN')
            source_lang_mapped = source_lang.replace('zh-cn', 'zh-CN') if source_lang != 'auto' else 'auto'
            
            translator = GoogleTranslator(source=source_lang_mapped, target=target_lang_mapped)
            result = translator.translate(text)
            return result
        except Exception as e:
            logger.error(f"Translation error: {e}")
            return text
    
    def get_language_name(self, lang_code: str) -> str:
        """Get language name from code"""
        return self.SUPPORTED_LANGUAGES.get(lang_code, 'English')


# Global translator instance
translator = TranslationService()