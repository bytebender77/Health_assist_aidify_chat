"""
Embedding generation for RAG
"""
from sentence_transformers import SentenceTransformer
import numpy as np
from typing import List
from config.settings import settings
from src.utils.logger import logger


class EmbeddingService:
    """Generate embeddings for text"""
    
    def __init__(self):
        try:
            self.model = SentenceTransformer(settings.EMBEDDING_MODEL)
            logger.info(f"Embedding model loaded: {settings.EMBEDDING_MODEL}")
        except Exception as e:
            logger.error(f"Error loading embedding model: {e}")
            raise
    
    def encode(self, texts: List[str]) -> np.ndarray:
        """Generate embeddings for list of texts"""
        try:
            embeddings = self.model.encode(
                texts,
                show_progress_bar=False,
                convert_to_numpy=True
            )
            return embeddings
        except Exception as e:
            logger.error(f"Error generating embeddings: {e}")
            raise
    
    def encode_single(self, text: str) -> np.ndarray:
        """Generate embedding for single text"""
        return self.encode([text])[0]


# Global embedding service
embedding_service = EmbeddingService()