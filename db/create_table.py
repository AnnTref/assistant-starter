import asyncio
from db.chatbot.session import Base, engine
from db.models.user import User
from db.models.message import Message
#from db.chatbot.session import SessionLocal


async def init_db() -> None:
    print("Создаём таблицы в базе данных")

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    print("Готово - таблицы в базе данных созданы")


if __name__ == '__main__':
    asyncio.run(init_db())