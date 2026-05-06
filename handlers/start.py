from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, ReplyKeyboardMarkup, CallbackQuery
from lexicons.lexicon_ru import START_TEXT, ADD_HABIT_TEXT, DELETE_HABIT_TEXT
from keyboards.start_kb import start_kb

router = Router()

@router.message(Command(commands=['start']))
async def start(message: Message):
    await message.answer(
        text = START_TEXT,
        reply_markup = await start_kb()
    )

@router.callback_query(F.data.startswith('add_'))
async def add_habit(data: CallbackQuery):
    await data.message.answer(
        text = ADD_HABIT_TEXT
    )

@router.callback_query(F.data.startswith('delete_'))
async def delete_habit(data: CallbackQuery):
    await data.message.answer(
        text = DELETE_HABIT_TEXT
    )