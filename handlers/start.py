from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, ReplyKeyboardMarkup, CallbackQuery
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

from lexicons.lexicon_ru import START_TEXT, ADD_HABIT_TEXT, DELETE_HABIT_TEXT, ADDED_TASK
from keyboards.start_kb import start_kb, delete_kb

router = Router()
class Traker(StatesGroup):
    task = State()
    delete_task = State()

@router.message(Command(commands=['start']))
async def start(message: Message):
    await message.answer(
        text = START_TEXT,
        reply_markup = await start_kb()
    )

@router.callback_query(F.data.startswith('add_'))
async def add_habit(data: CallbackQuery, state: FSMContext):
    await state.set_state(Traker.task)
    await data.message.answer(
        text = ADD_HABIT_TEXT
    )


@router.message(Traker.task)
async def create_task(message: Message, state: FSMContext):
    data = await state.get_data()
    await state.update_data({str(len(data)): message.text})
    with open("users_ids.txt", mode="a") as f:
        f.write(f"{message.from_user.id}-{message.text}\n")

    await state.set_state(None)
    await message.answer(
        text = ADDED_TASK
    )
    await start(message)
    print(f"Пользователь {message.from_user.id} добавил задачу")

#добавить кнопки с задачами по нажатию на кнопку удалить
@router.callback_query(F.data.startswith('delete_'))
async def delete_habit(callbackdata: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    if not data:
        await callbackdata.answer("У вас нет привычек чтобы удалять")
    await state.set_state(Traker.delete_task)
    await callbackdata.message.answer(
        text = DELETE_HABIT_TEXT,
        reply_markup = await delete_kb(data)
    )
    print(f"Пользователь {callbackdata.from_user.id} добавил задачу")
@router.callback_query(Traker.delete_task)
async def delete_habit(callbackdata: CallbackQuery, state: FSMContext):
    data = await state.get_data()

    if callbackdata.data in data:
        text = data[callbackdata.data]
        del data[callbackdata.data]
        await state.set_data(data)
        with open("users_ids.txt", mode="r") as f:
            s = f.readlines()
        with open("users_ids.txt", mode="w+") as f:
            del_data = f"{callbackdata.from_user.id}-{text}\n"
            if del_data in s:
                s.remove(del_data)
                f.writelines(s)


    await state.set_state(None)
    await start(callbackdata.message)
    print(f"Пользователь {callbackdata.from_user.id} удалил задачу")