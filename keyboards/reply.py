from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def start_keyboard():
    kb_list = [
        [KeyboardButton(text='С курицей🍗'), KeyboardButton(text='С говядиной🐮')],
        [KeyboardButton(text='С фалафелем🧆')]
    ]
    keyboard = ReplyKeyboardMarkup(keyboard=kb_list, resize_keyboard=True)
    return keyboard