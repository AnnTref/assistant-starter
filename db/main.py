from db.chatbot.session import Base, engine
from models.user import User
from models.message import Message
from pathlib import Path
from sqlalchemy import inspect


session = SessionLocal()
new_user = User(name="Маруся")
session.add(new_user)
session.commit()
session.refresh(new_user)

genres = session.query(User).all()

session.close()