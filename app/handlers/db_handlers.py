from aiogram import Router, types
from aiogram.filters import Command
import logging
import db.save_form
from db.save_form import get_last_messages
router = Router()

@router.message(Command('dbping'))
async def pdb_ping(message: types.Message):
    await message.answer("DB-модуль подключен")


@router.message(Command('last'))
async def command_last(message: types.Message):
    try:
        messages = await get_last_messages(message.from_user.id)

        if not messages:
            await message.answer("История сообщений пуста.")
            return

        result_text = "Последние сообщения:\n\n"

        for text, created_at in messages:
            result_text += (
                f"{text} — {created_at:%d.%m.%Y %H:%M:%S}\n"
            )

        await message.answer(result_text)

    except Exception:
        logging.exception("Ошибка получения истории")
        await message.answer(
            "Не удалось получить историю. Попробуйте позже."
        )