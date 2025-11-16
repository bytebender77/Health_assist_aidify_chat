"""
Setup script to initialize the knowledge base
"""
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.rag.knowledge_base import knowledge_base
from src.utils.logger import logger


def main():
    """Initialize knowledge base with medical data"""
    logger.info("Starting knowledge base setup...")
    
    try:
        # Load all medical knowledge
        knowledge_base.load_medical_knowledge()
        
        # Test search functionality
        logger.info("\nTesting knowledge base search...")
        
        test_queries = [
            "fever treatment",
            "CPR instructions",
            "anxiety coping strategies",
            "pregnancy warning signs"
        ]
        
        for query in test_queries:
            logger.info(f"\nQuery: {query}")
            results = knowledge_base.search(query, n_results=1)
            if results:
                logger.info(f"Found: {results[0]['metadata']}")
            else:
                logger.warning(f"No results found for: {query}")
        
        logger.info("\n✅ Knowledge base setup complete!")
        logger.info(f"Data persisted in: {knowledge_base.client._settings.persist_directory}")
    
    except Exception as e:
        logger.error(f"❌ Setup failed: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()