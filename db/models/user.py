from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from db.chatbot.session import Base

class User(Base):
    __tablename__ = 'user'
    id = Column(Integer, primary_key=True)
    tg_id = Column(Integer, unique=True, nullable=True)
    name = Column(String, nullable=False)
    city = Column(String, nullable=False)

message = relationship("Message", back_populates="user")
