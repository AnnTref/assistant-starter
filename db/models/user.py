from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import Mapped, mapped_column,relationship
from db.chatbot.session import Base

class User(Base):
    __tablename__ = 'user'
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )
    tg_id: Mapped[int] = mapped_column(
        Integer,
        unique=True,
        nullable=False,
        index=True,
    )
    name: Mapped[str | None] = mapped_column(
        String,
        nullable=True,
    )
    city = Mapped[str | None] = mapped_column(
        String,
        nullable=True,
    )

message = relationship("Message", back_populates="user")
