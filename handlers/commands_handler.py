from aiogram import Router
from aiogram.fsm import state
from aiogram.types import Message
from aiogram.filters import Command
from keyboards.inline import info_inline, start_keyboard, again_fact_keyboard
from aiogram.fsm.context import FSMContext

from services.dialog_gpt import dialog_gpt_func
from states import Person, GPTDialog
from services.random_fact import get_fact

router = Router()


@router.message(Command('start'))
async def start_handler(message:Message):
    await message.answer("Выбери из предложенного", reply_markup=start_keyboard())

@router.message(Person.name)
async def name_handler(message: Message, state: FSMContext):
    await message.answer(f'Окей {message.text}, а сколько тебе лет?')
    await state.update_data(name=message.text)
    await state.set_state(Person.age)


@router.message(Person.age)
async def age_handler(message: Message, state: FSMContext):
    await message.answer(f'Тебе {message.text}. Откуда ты?')
    await state.update_data(age=message.text)
    await state.set_state(Person.city)


@router.message(Person.city)
async def city_handler(message: Message, state: FSMContext):
    await state.update_data(city=message.text)
    data = await state.get_data() #{'name', 'age', 'city'}
    name = data.get('name')
    age = data.get('age')
    city = data.get('city')
    await message.answer(f'Я запомнил твои данные:\nИмя - {name}\nВозраст - {age},\nГород - {city}')
    await state.clear()


@router.message(Command('info'))
async def info_handler(message: Message):
    await message.answer('Ознакомся с ботом', reply_markup=info_inline())


@router.message(Command('random'))
async def random_handler(message: Message):
    await message.answer('Сейчас верну тебе рандомный факт')
    fact = await get_fact()
    await message.answer(f'{fact}', reply_markup=again_fact_keyboard())


@router.message(Command('gpt'))
async def random_handler(message: Message):
    await message.answer('Что интересует?')
    await state.set_state(GPTDialog.message)


@router.message(GPTDialog.message)
async def gpt_message_handler(message: Message):
    await state.clear
    text = await dialog_gpt_func(message.text)
    await message.answer(f'{text}')