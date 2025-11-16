"""
RAG Knowledge Base using ChromaDB
"""
import json
import chromadb
from chromadb.config import Settings
from pathlib import Path
from typing import List, Dict, Any
from config.settings import settings
from src.rag.embeddings import embedding_service
from src.utils.logger import logger


class KnowledgeBase:
    """Vector database for medical knowledge"""
    
    def __init__(self):
        # Initialize ChromaDB
        self.client = chromadb.Client(Settings(
            persist_directory=settings.CHROMA_PERSIST_DIR,
            anonymized_telemetry=False
        ))
        
        # Collections for different knowledge domains
        self.medical_collection = self._get_or_create_collection("medical_knowledge")
        self.first_aid_collection = self._get_or_create_collection("first_aid")
        self.mental_health_collection = self._get_or_create_collection("mental_health")
        self.womens_health_collection = self._get_or_create_collection("womens_health")
        
        logger.info("Knowledge base initialized")
    
    def _get_or_create_collection(self, name: str):
        """Get or create a collection"""
        try:
            return self.client.get_or_create_collection(
                name=name,
                metadata={"hnsw:space": "cosine"}
            )
        except Exception as e:
            logger.error(f"Error creating collection {name}: {e}")
            raise
    
    def load_medical_knowledge(self):
        """Load medical knowledge from JSON files"""
        data_dir = Path("data/medical_knowledge")
        
        # Load WHO guidelines
        self._load_json_to_collection(
            data_dir / "who_guidelines.json",
            self.medical_collection,
            "who_guidelines"
        )
        
        # Load first aid
        self._load_json_to_collection(
            data_dir / "first_aid.json",
            self.first_aid_collection,
            "first_aid"
        )
        
        # Load mental health
        self._load_json_to_collection(
            data_dir / "mental_health.json",
            self.mental_health_collection,
            "mental_health"
        )
        
        # Load women's health
        self._load_json_to_collection(
            data_dir / "womens_health.json",
            self.womens_health_collection,
            "womens_health"
        )
        
        logger.info("Medical knowledge loaded successfully")
    
    def _load_json_to_collection(self, file_path: Path, collection, source: str):
        """Load JSON file into collection"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Check if collection is empty
            if collection.count() > 0:
                logger.info(f"{source} already loaded, skipping...")
                return
            
            documents = []
            metadatas = []
            ids = []
            
            # Process based on source type
            if source == "who_guidelines":
                for condition in data.get("common_conditions", []):
                    doc_text = self._format_medical_condition(condition)
                    documents.append(doc_text)
                    metadatas.append({
                        "source": source,
                        "condition_id": condition["id"],
                        "type": "medical_condition"
                    })
                    ids.append(f"medical_{condition['id']}")
            
            elif source == "first_aid":
                for emergency in data.get("emergencies", []):
                    doc_text = self._format_first_aid(emergency)
                    documents.append(doc_text)
                    metadatas.append({
                        "source": source,
                        "emergency_id": emergency["id"],
                        "type": "first_aid"
                    })
                    ids.append(f"firstaid_{emergency['id']}")
            
            elif source == "mental_health":
                # Load coping strategies
                for category_data in data.get("coping_strategies", []):
                    for technique in category_data.get("techniques", []):
                        doc_text = self._format_mental_health_technique(technique, category_data["category"])
                        documents.append(doc_text)
                        metadatas.append({
                            "source": source,
                            "category": category_data["category"],
                            "type": "coping_strategy"
                        })
                        ids.append(f"mental_{category_data['category']}_{technique['name']}")
            
            elif source == "womens_health":
                for topic in data.get("topics", []):
                    doc_text = self._format_womens_health(topic)
                    documents.append(doc_text)
                    metadatas.append({
                        "source": source,
                        "topic_id": topic["id"],
                        "type": "womens_health"
                    })
                    ids.append(f"womens_{topic['id']}")
            
            # Add to collection
            if documents:
                collection.add(
                    documents=documents,
                    metadatas=metadatas,
                    ids=ids
                )
                logger.info(f"Loaded {len(documents)} documents from {source}")
        
        except Exception as e:
            logger.error(f"Error loading {file_path}: {e}")
            raise
    
    def _format_medical_condition(self, condition: Dict) -> str:
        """Format medical condition for embedding"""
        return f"""
Condition: {condition['name']}
Symptoms: {', '.join(condition.get('symptoms', []))}
Home Care: {' '.join(condition.get('home_care', []))}
Warning Signs: {' '.join(condition.get('warning_signs', []))}
Prevention: {' '.join(condition.get('prevention', []))}
"""
    
    def _format_first_aid(self, emergency: Dict) -> str:
        """Format first aid for embedding"""
        steps = '\n'.join(emergency.get('steps', []))
        return f"""
Emergency: {emergency['name']}
When to use: {emergency.get('when_to_use', '')}
Steps: {steps}
Do not: {' '.join(emergency.get('do_not', []))}
"""
    
    def _format_mental_health_technique(self, technique: Dict, category: str) -> str:
        """Format mental health technique for embedding"""
        description = technique.get('description', '')
        steps = '\n'.join(technique.get('steps', []))
        return f"""
Category: {category}
Technique: {technique['name']}
Description: {description}
Steps: {steps}
When to use: {technique.get('when_to_use', '')}
"""
    
    def _format_womens_health(self, topic: Dict) -> str:
        """Format women's health topic for embedding"""
        return f"""
Topic: {topic['name']}
Content: {json.dumps(topic, indent=2)}
"""
    
    def search(self, query: str, collection_name: str = "medical_knowledge", n_results: int = 3) -> List[Dict[str, Any]]:
        """Search knowledge base"""
        try:
            # Get appropriate collection
            collection_map = {
                "medical_knowledge": self.medical_collection,
                "first_aid": self.first_aid_collection,
                "mental_health": self.mental_health_collection,
                "womens_health": self.womens_health_collection
            }
            
            collection = collection_map.get(collection_name, self.medical_collection)
            
            # Search
            results = collection.query(
                query_texts=[query],
                n_results=n_results
            )
            
            # Format results
            formatted_results = []
            for i in range(len(results['documents'][0])):
                formatted_results.append({
                    "content": results['documents'][0][i],
                    "metadata": results['metadatas'][0][i],
                    "distance": results['distances'][0][i] if 'distances' in results else None
                })
            
            return formatted_results
        
        except Exception as e:
            logger.error(f"Error searching knowledge base: {e}")
            return []
    
    def get_relevant_context(self, query: str, query_type: str = "general") -> str:
        """Get relevant context for query"""
        # Determine which collection to search
        collection_name = "medical_knowledge"
        
        if any(word in query.lower() for word in ["emergency", "cpr", "choking", "bleeding", "burn"]):
            collection_name = "first_aid"
        elif any(word in query.lower() for word in ["anxiety", "depression", "stress", "mental", "suicide"]):
            collection_name = "mental_health"
        elif any(word in query.lower() for word in ["pregnancy", "period", "menstrual", "breast", "postpartum"]):
            collection_name = "womens_health"
        
        # Search knowledge base
        results = self.search(query, collection_name, n_results=2)
        
        if not results:
            return ""
        
        # Combine results
        context = "\n\n=== RELEVANT MEDICAL KNOWLEDGE ===\n"
        for result in results:
            context += f"\n{result['content']}\n"
        context += "\n=== END OF KNOWLEDGE BASE ===\n"
        
        return context


# Global knowledge base instance
knowledge_base = KnowledgeBase()