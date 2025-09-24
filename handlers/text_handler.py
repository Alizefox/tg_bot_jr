from aiogram import Router, F
from aiogram.types import Message, FSInputFile
from keyboards.reply import start_keyboard

router = Router()


@router.message(F.text.lower() == 'привет')
async def text_handler(message: Message):
    await message.answer(f'Это текст. Вот что ты написал: {message.text}')

@router.message(F.text.lower() == 'начинка')
async def fill_handler(message: Message):
    await message.answer('С чем будешь шаурму?', reply_markup=start_keyboard())

@router.message(F.text.lower() == 'С курицей🍗')
async def fill_handler(message: Message):
    await message.answer('Превосходный выбор')

@router.message(F.text.lower() == 'С говядиной🐮')
async def fill_handler(message: Message):
    await message.answer('Отличный выбор')

@router.message(F.text.lower() == 'С фалафелем🧆')
async def fill_handler(message: Message):
    await message.answer('Хороший выбор')