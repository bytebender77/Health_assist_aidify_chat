"""
Test script for the health assistant bot
"""
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.bot.message_processor import message_processor
from src.utils.logger import logger


def test_message(message: str, phone: str = "whatsapp:+1234567890"):
    """Test a message"""
    print(f"\n{'='*80}")
    print(f"USER: {message}")
    print(f"{'='*80}")
    
    result = message_processor.process_message(phone, message)
    
    print(f"\nSeverity: {result['severity']}")
    print(f"Language: {result['language']}")
    print(f"LLM Used: {result['llm_used']}")
    print(f"\nBOT RESPONSE:\n{result['response']}")
    print(f"{'='*80}\n")


def main():
    """Run test scenarios"""
    logger.info("Starting bot tests...")
    
    # Initialize knowledge base
    from src.rag.knowledge_base import knowledge_base
    knowledge_base.load_medical_knowledge()
    
    print("\n🧪 TESTING AI HEALTH ASSISTANT BOT\n")
    
    # Test 1: General symptom
    test_message("I have a fever and headache for 2 days")
    
    # Test 2: Emergency
    test_message("My father is having severe chest pain and can't breathe")
    
    # Test 3: Mental health
    test_message("I've been feeling very anxious and can't sleep")
    
    # Test 4: Women's health
    test_message("I'm pregnant and have severe abdominal pain")
    
    # Test 5: First aid
    test_message("How do I perform CPR?")
    
    # Test 6: Multilingual (Hindi - will auto-translate)
    test_message("मुझे बुखार है")
    
    print("\n✅ All tests completed!")


if __name__ == "__main__":
    main()