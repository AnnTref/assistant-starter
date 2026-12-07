from aiogram import Router, types, F
from aiogram.filters.command import Command
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
import logging
from db.save_form import save_form

router = Router()

class Form(StatesGroup):
    name = State()
    city = State()

@router.message(Command('form'))
async def form_start(message: types.Message, state: FSMContext):
    await state.clear()
    await state.set_state(Form.name)
    await message.answer("Введите имя")


@router.message(Form.name, F.text.regexp(r"^[а-яА-ЯёЁ\s-]+$"))
async def name_entered(message: types.Message, state: FSMContext):
    entered_name = message.text
    await message.answer(f"Привет, {entered_name}!")
    await state.update_data(input_name=entered_name)
    await state.set_state(Form.city)
    await message.answer("Введите город")

@router.message(Form.name)
async def name_invalid_input(message: types.Message):
    await message.answer("Пожалуйста, введите имя на кириллице и без цифр")

@router.message(Form.city, F.text.regexp(r"^[а-яА-ЯёЁ\s-]+$"))
async def city_entered(message: types.Message, state: FSMContext):
    entered_city = message.text
    await message.answer(f"город {entered_city}")

    await state.update_data(input_city=entered_city)

    data = await state.get_data()

    name = data.get('input_name')
    city = data.get('input_city')

    try:
        await save_form(
            tg_id=message.from_user.id,
            name=name,
            city=city,
        )
    except Exception:
        logging.exception("Ошибка сохранения анкеты")

        await message.answer(
            "Не удалось сохранить анкету. "
            "Пожалуйста, попробуйте ввести данные ещё раз."
        )
        return


    result_text = f"""
        Итого:
        Имя - {name}
        Город - {city}
    """
    await message.answer(result_text)

    await state.clear()

@router.message(Form.city)
async def city_invalid_input(message: types.Message):
    await message.answer("Пожалуйста, введите город на кириллице и без цифр")