from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def info_inline():
    kb_list = [
        [InlineKeyboardButton(text='Состояние бота🤖', callback_data='feeling_bot'),
         InlineKeyboardButton(text='Рассылка📧', callback_data='text_send')],
        [InlineKeyboardButton(text='Мой Github©️', url='https://github.com/Alizefox')]
    ]
    keyboard = InlineKeyboardMarkup(inline_keyboard=kb_list)
    return keyboard

def start_keyboard():
    kb_list = [
        [InlineKeyboardButton(text='Интересный факт🎲', callback_data='random_fact')],
        [InlineKeyboardButton(text='ChatGPT🤖', callback_data='chat_gpt')],
        [InlineKeyboardButton(text='Общение с личностью👥', callback_data='famous')],
        [InlineKeyboardButton(text='Квиз🧩', callback_data='qviz')],
        [InlineKeyboardButton(text='Переводчик🌍', callback_data='translate')],
        [InlineKeyboardButton(text='Рекомендации фильмов🎥', callback_data='recommendation')]
    ]
    keyboard = InlineKeyboardMarkup(inline_keyboard=kb_list)
    return keyboard

def start_keyboard():
    kb_list = [
        [InlineKeyboardButton(text='Интересный факт🎲', callback_data='random_fact')],
        [InlineKeyboardButton(text='ChatGPT🤖', callback_data='chat_gpt')],
        [InlineKeyboardButton(text='Общение с личностью👥', callback_data='famous')],
        [InlineKeyboardButton(text='Квиз🧩', callback_data='qviz')],
        [InlineKeyboardButton(text='Переводчик🌍', callback_data='translate')],
        [InlineKeyboardButton(text='Рекомендации фильмов🎥', callback_data='recommendation')]
    ]
    keyboard = InlineKeyboardMarkup(inline_keyboard=kb_list)
    return keyboard

def again_fact_keyboard():
    kb_list = [
        [InlineKeyboardButton(text='Хочу ещё факт✨', callback_data='again_fact')]
    ]
    keyboard = InlineKeyboardMarkup(inline_keyboard=kb_list)
    return keyboard