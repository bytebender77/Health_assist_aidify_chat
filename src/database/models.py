"""
Database models
"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Text, Boolean, JSON, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship


Base = declarative_base()


class User(Base):
    """User model"""
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True)
    phone_number = Column(String(20), unique=True, nullable=False, index=True)
    preferred_language = Column(String(10), default='en')
    created_at = Column(DateTime, default=datetime.utcnow)
    last_active = Column(DateTime, default=datetime.utcnow)
    is_active = Column(Boolean, default=True)
    
    # Relationship
    conversations = relationship("Conversation", back_populates="user")
    
    def __repr__(self):
        return f"<User {self.phone_number}>"


class Conversation(Base):
    """Conversation history"""
    __tablename__ = 'conversations'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), index=True, nullable=True)
    phone_number = Column(String(20), nullable=False)
    message_type = Column(String(50))  # symptom_check, emergency, mental_health
    user_message = Column(Text)
    bot_response = Column(Text)
    severity_level = Column(String(20))
    language = Column(String(10))
    llm_used = Column(String(20))  # gemini or openai
    meta_data = Column(JSON)  # Note: renamed from 'metadata' as it's reserved in SQLAlchemy
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    
    # Relationship
    user = relationship("User", back_populates="conversations")
    
    def __repr__(self):
        return f"<Conversation {self.id} - {self.phone_number}>"


class Analytics(Base):
    """Usage analytics"""
    __tablename__ = 'analytics'
    
    id = Column(Integer, primary_key=True)
    date = Column(DateTime, default=datetime.utcnow, index=True)
    total_messages = Column(Integer, default=0)
    unique_users = Column(Integer, default=0)
    emergency_cases = Column(Integer, default=0)
    languages_used = Column(JSON)
    avg_response_time = Column(Integer)  # milliseconds
    
    def __repr__(self):
        return f"<Analytics {self.date}>"