"""
Redis caching utilities
"""
import json
import redis
from typing import Optional, Any
from config.settings import settings
from src.utils.logger import logger


class CacheManager:
    """Redis-based cache manager"""
    
    def __init__(self):
        try:
            self.redis_client = redis.from_url(
                settings.REDIS_URL,
                decode_responses=True
            )
            self.redis_client.ping()
            logger.info("Redis connection established")
        except Exception as e:
            logger.warning(f"Redis unavailable, using in-memory cache: {e}")
            self.redis_client = None
            self._memory_cache = {}
    
    def get(self, key: str) -> Optional[Any]:
        """Get value from cache"""
        try:
            if self.redis_client:
                value = self.redis_client.get(key)
                return json.loads(value) if value else None
            else:
                return self._memory_cache.get(key)
        except Exception as e:
            logger.error(f"Cache get error: {e}")
            return None
    
    def set(self, key: str, value: Any, ttl: int = None) -> bool:
        """Set value in cache with TTL"""
        try:
            ttl = ttl or settings.CACHE_TTL
            if self.redis_client:
                return self.redis_client.setex(
                    key,
                    ttl,
                    json.dumps(value)
                )
            else:
                self._memory_cache[key] = value
                return True
        except Exception as e:
            logger.error(f"Cache set error: {e}")
            return False
    
    def delete(self, key: str) -> bool:
        """Delete key from cache"""
        try:
            if self.redis_client:
                return bool(self.redis_client.delete(key))
            else:
                return bool(self._memory_cache.pop(key, None))
        except Exception as e:
            logger.error(f"Cache delete error: {e}")
            return False
    
    def get_conversation_history(self, user_id: str) -> list:
        """Get user's conversation history"""
        key = f"conversation:{user_id}"
        history = self.get(key)
        return history or []
    
    def add_to_conversation(self, user_id: str, role: str, message: str):
        """Add message to conversation history"""
        key = f"conversation:{user_id}"
        history = self.get_conversation_history(user_id)
        
        history.append({
            "role": role,
            "content": message
        })
        
        # Keep only last N messages
        history = history[-settings.MAX_CONVERSATION_HISTORY:]
        
        self.set(key, history, ttl=7200)  # 2 hours


# Global cache instance
cache = CacheManager()