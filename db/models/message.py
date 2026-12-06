from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship
from db.chatbot.session import Base

class Message(Base):
    __tablename__ = 'message'
    id = Column(Integer, ForeignKey('user.id'))
    user = Column(Integer, nullable=False)
    text = Column(String, nullable=False)
    created_at = Column(String, nullable=False)

message = relationship("User", back_populates="message")
