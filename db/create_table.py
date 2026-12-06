from db.chatbot.session import Base, engine
from models.user import User
from models.message import Message


if __name__ == '__main__':
    print("Создаем таблицы")
    Base.metadata.create_all(bind=engine)
    print("Создали таблицы")