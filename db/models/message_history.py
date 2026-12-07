from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship
from db.chatbot.session import Base

class MessageHistory(Base):
    __tablename__ = 'message_history'
    id = Column(Integer, primary_key=True)
    user = Column(Integer)
    text = Column(String)
    created_at = Column(String)

#message = relationship("User", back_populates="message")