from aiogram import Router, types, F


router = Router()

@router.message(F.text == "FAQ")
async def on_faq_button(message: types.Message):
    await message.answer(f"Это тестовое FAQ")
    #await message.answer(f"Можно спросить у ИИ, выберите кнопку")


@router.message(F.text == "О нас")
async def on_about_button(message: types.Message):
    await message.answer(f"Тестовое описание проекта")


@router.message(F.text & ~F.text.startswith('/'))
async def echo(message: types.Message):
    text = message.text
    await message.answer(text)