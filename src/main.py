"""
Flask application - Main entry point
"""
import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from flask import Flask, request, jsonify
import sentry_sdk
from sentry_sdk.integrations.flask import FlaskIntegration
from sqlalchemy import text
from config.settings import settings
from src.bot.whatsapp_handler import whatsapp_handler
from src.utils.logger import logger


# Initialize Sentry (optional)
if settings.SENTRY_DSN:
    sentry_sdk.init(
        dsn=settings.SENTRY_DSN,
        integrations=[FlaskIntegration()],
        traces_sample_rate=1.0
    )

# Create Flask app
app = Flask(__name__)
app.config['SECRET_KEY'] = settings.SECRET_KEY


@app.route('/')
def home():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "service": "AI Health Assistant",
        "version": "1.0.0"
    })


@app.route('/webhook', methods=['POST'])
def webhook():
    """Twilio WhatsApp webhook"""
    logger.info("Webhook received")
    return whatsapp_handler.handle_incoming_message()


@app.route('/health', methods=['GET'])
def health_check():
    """Detailed health check"""
    try:
        # Check database
        from src.database.db_manager import db_manager
        with db_manager.get_session() as session:
            session.execute(text("SELECT 1"))
        
        # Check Redis
        from src.utils.cache import cache
        cache.set("health_check", "ok", ttl=10)
        
        return jsonify({
            "status": "healthy",
            "database": "connected",
            "cache": "connected",
            "llm": {
                "gemini": "configured",
                "openai": "configured"
            }
        }), 200
    
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        return jsonify({
            "status": "unhealthy",
            "error": str(e)
        }), 500


@app.route('/stats', methods=['GET'])
def stats():
    """Get usage statistics"""
    try:
        from src.database.db_manager import db_manager
        from src.database.models import User, Conversation
        from sqlalchemy import func
        
        with db_manager.get_session() as session:
            total_users = session.query(User).count()
            total_conversations = session.query(Conversation).count()
            
            # Get severity distribution
            severity_dist = session.query(
                Conversation.severity_level,
                func.count(Conversation.id)
            ).group_by(Conversation.severity_level).all()
            
            # Get language distribution
            lang_dist = session.query(
                Conversation.language,
                func.count(Conversation.id)
            ).group_by(Conversation.language).all()
        
        return jsonify({
            "total_users": total_users,
            "total_conversations": total_conversations,
            "severity_distribution": dict(severity_dist),
            "language_distribution": dict(lang_dist)
        })
    
    except Exception as e:
        logger.error(f"Error fetching stats: {e}")
        return jsonify({"error": str(e)}), 500


@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Not found"}), 404


@app.errorhandler(500)
def internal_error(error):
    logger.error(f"Internal server error: {error}")
    return jsonify({"error": "Internal server error"}), 500


def find_available_port(start_port: int, max_attempts: int = 10) -> int:
    """Find an available port starting from start_port"""
    import socket
    
    for i in range(max_attempts):
        port = start_port + i
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        try:
            sock.bind(('localhost', port))
            sock.close()
            return port
        except OSError:
            continue
    
    # If all attempts failed, raise an error
    raise RuntimeError(f"Could not find an available port starting from {start_port}")


if __name__ == '__main__':
    # Initialize knowledge base on startup
    logger.info("Starting AI Health Assistant...")
    
    from src.rag.knowledge_base import knowledge_base
    knowledge_base.load_medical_knowledge()
    
    # Find available port (try configured port first, then auto-detect)
    try:
        port = find_available_port(settings.PORT)
        if port != settings.PORT:
            logger.info(f"Port {settings.PORT} is in use, using port {port} instead")
    except RuntimeError:
        logger.error(f"Could not find an available port starting from {settings.PORT}")
        raise
    
    logger.info(f"Starting Flask app on port {port}")
    
    # Run app
    app.run(
        host='0.0.0.0',
        port=port,
        debug=settings.DEBUG
    )