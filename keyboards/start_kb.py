from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from lexicons.lexicon_ru import START_BTN_TEXT


async def start_kb():
    list_btns = []
    for keys, values in START_BTN_TEXT.items():
        btn = InlineKeyboardButton(
            text = keys,
            callback_data = values
        )
        list_btns.append([btn])
    keyboards = InlineKeyboardMarkup(
        inline_keyboard=list_btns
    )

    return keyboards

async def delete_kb(data):
    list_btns = []
    for keys, values in data.items():
        btn = InlineKeyboardButton(
            text = values,
            callback_data = keys
        )
        list_btns.append([btn])
    keyboards = InlineKeyboardMarkup(
        inline_keyboard=list_btns
    )

    return keyboards