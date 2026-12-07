from sqlalchemy import select
from db.chatbot.session import get_session
from db.models import User, Message


async def save_form(tg_id: int, name: str, city: str):
    async with get_session() as session:
        user = await session.scalar(
            select(User).where(User.tg_id == tg_id)
        )

        if user is None:
            user = User(
                tg_id=tg_id,
                name=name,
                city=city,
            )
            session.add(user)

        else:
            user.name = name
            user.city = city

        await session.flush()

        new_message = Message(
            user_id=user.id,
            text="Анкета заполнена",
        )

        session.add(new_message)

        await session.commit()


async def get_last_messages(tg_id: int):
    async with get_session() as session:
        user_id = await session.scalar(
            select(User.id).where(User.tg_id == tg_id)
        )

        result = await session.execute(
            select(Message.text, Message.created_at)
            .where(Message.user_id == user_id)
            .order_by(Message.created_at.desc())
            .limit(5)
        )

        return result.all()