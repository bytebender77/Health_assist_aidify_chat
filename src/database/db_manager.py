"""
Database manager
"""
from datetime import datetime
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from contextlib import contextmanager
from config.settings import settings
from src.database.models import Base, User, Conversation, Analytics
from src.utils.logger import logger


class DatabaseManager:
    """Manage database connections and operations"""
    
    def __init__(self):
        self.engine = create_engine(
            settings.DATABASE_URL,
            pool_pre_ping=True,
            echo=settings.DEBUG
        )
        self.SessionLocal = sessionmaker(
            autocommit=False,
            autoflush=False,
            bind=self.engine
        )
        self.create_tables()
    
    def create_tables(self):
        """Create all tables"""
        try:
            Base.metadata.create_all(bind=self.engine)
            logger.info("Database tables created successfully")
        except Exception as e:
            logger.error(f"Error creating tables: {e}")
    
    @contextmanager
    def get_session(self) -> Session:
        """Get database session"""
        session = self.SessionLocal()
        try:
            yield session
            session.commit()
        except Exception as e:
            session.rollback()
            logger.error(f"Database session error: {e}")
            raise
        finally:
            session.close()
    
    def get_or_create_user(self, phone_number: str) -> dict:
        """Get existing user or create new one
        
        Returns dict with user data to avoid detached instance issues
        """
        with self.get_session() as session:
            user = session.query(User).filter_by(phone_number=phone_number).first()
            
            if not user:
                user = User(phone_number=phone_number)
                session.add(user)
                session.commit()
                session.refresh(user)
                logger.info(f"New user created: {phone_number}")
            else:
                user.last_active = datetime.utcnow()
                session.commit()
            
            # Access attributes while session is still active
            return {
                "id": user.id,
                "phone_number": user.phone_number,
                "preferred_language": user.preferred_language,
                "created_at": user.created_at,
                "last_active": user.last_active,
                "is_active": user.is_active
            }
    
    def save_conversation(self, conversation_data: dict):
        """Save conversation to database"""
        with self.get_session() as session:
            conversation = Conversation(**conversation_data)
            session.add(conversation)
            logger.info(f"Conversation saved for {conversation_data.get('phone_number')}")


# Global database manager
db_manager = DatabaseManager()