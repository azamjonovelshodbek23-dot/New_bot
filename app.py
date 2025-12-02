from aiogram import Bot, Dispatcher, types, F
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from aiogram.types import Message, InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import CommandStart, Command
import asyncio

bot = Bot(token="8249865953:AAHkAw9XUFN0EJWJmmT__7y_QbEcwizGkUE")
dp = Dispatcher()


start_keyboard = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Taomlar"), KeyboardButton(text="Ichimliklar"), KeyboardButton(text="tel")]
], resize_keyboard=True)

@dp.message(CommandStart())
async def start_handler(message: Message, state: FSMContext):
    await message.answer(text=f"Assalomu alaykum bizning botga xush kelibsiz! {message.from_user.full_name}", reply_markup=start_keyboard)

@dp.message(F.text == "Taomlar")
async def taom_fucn(message: Message):
    await message.answer(text="Quyidagilar bizning oshxonamiz taomlar:", reply_markup=taomlar_keyboard)

taomlar_keyboard = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Osh🍛"), KeyboardButton(text="Sho'rva🍲"), KeyboardButton(text="Xo'rda🥘")]
], resize_keyboard=True)

ichimlik_keyboard = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Pepsi🥤"), KeyboardButton(text="Fanta🥤"), KeyboardButton(text="Cola🥤")]
], resize_keyboard=True)

@dp.message(F.text == "Ichimliklar")
async def ichimlik_func(message: Message):
    await message.answer(text="Quyidagilar bizning oshxonamiz ichimliklari:", reply_markup=ichimlik_keyboard)

@dp.message(F.text == "Osh🍛")
async def osh_func(message: Message):
    await message.answer(text="1 pors osh 25000 so'm", reply_markup=start_keyboard)

@dp.message(F.text == "Sho'rva🍲")
async def shorva_func(message: Message):
    await message.answer(text="Sho'rva 15000 so'm", reply_markup=start_keyboard)

@dp.message(F.text == "Xo'rda🥘")
async def xorda_func(message: Message):
    await message.answer(text="Xo'rda 20000 so'm", reply_markup=start_keyboard)

@dp.message(F.text == "Pepsi🥤")
async def pepsi_func(message: Message):
    await message.answer(text="Pepsi 1 litri 11000 so'm", reply_markup=start_keyboard)

@dp.message(F.text == "Fanta🥤")
async def fanta_func(message: Message):
    await message.answer(text="Fanta 1 litri 11000 so'm", reply_markup=start_keyboard)

@dp.message(F.text == "Cola🥤")
async def cola_func(message: Message):
    await message.answer(text="Cola 1 litri 11000 so'm", reply_markup=start_keyboard)

tel_keyboard = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Telefon raqam ulashish", request_contact=True)]
], resize_keyboard=True, one_time_keyboard=True)

class KontactState(StatesGroup):
    contact = State()

@dp.message(F.text == "tel")
async def tel_command_func(message: Message, state: FSMContext):
    await message.answer(text="Iltimos, telefon raqamingizni yuboring!", reply_markup=tel_keyboard)
    await state.set_state(KontactState.contact)

@dp.message(KontactState.contact)
async def contact_func(message: Message, state: FSMContext):
    if message.contact:
        await message.answer(text="Rahmat malumotingiz qabul qilindi!")
    else:
        await message.answer("Siz notog'ri malumot jonatdingiz iltimos contactni ulashing!", reply_markup=tel_keyboard)


async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())

# from aiogram import Bot, Dispatcher, types, F
# from aiogram.fsm.context import FSMContext
# from aiogram.fsm.state import StatesGroup, State
# from aiogram.types import Message, InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup, KeyboardButton
# from aiogram.filters import CommandStart, Command
# import asyncio
#
# bot = Bot(token="8249865953:AAHkAw9XUFN0EJWJmmT__7y_QbEcwizGkUE")
# dp = Dispatcher()
#
# class BuyurtmaState(StatesGroup):
#     taomlar = State()
#     ichimliklar = State()
#
#
# taom_keyboard = ReplyKeyboardMarkup(keyboard=[
#     [KeyboardButton(text="Kabob"), KeyboardButton(text="Burger"), KeyboardButton(text="Pizza")]
# ], resize_keyboard=True)
#
# @dp.message(CommandStart())
# async def start_func(message: Message, state: FSMContext):
#     await message.answer(text="Oshxonamizga xush kelibsiz!\nMenyuni tanlang!", reply_markup=taom_keyboard)
#     await state.set_state(BuyurtmaState.taomlar)
#
# ichimlik_keyboard = ReplyKeyboardMarkup(keyboard=[
#     [KeyboardButton(text="Cola"), KeyboardButton(text="Suv"), KeyboardButton(text="Choy")]
# ], resize_keyboard=True)
#
# @dp.message(BuyurtmaState.taomlar)
# async def taom_func(message: Message, state: FSMContext):
#     await state.update_data(taomlar=message.text)
#     await message.answer(text="Ichimlikni tanlang: ", reply_markup=ichimlik_keyboard)
#     await state.set_state(BuyurtmaState.ichimliklar)
#
# @dp.message(BuyurtmaState.ichimliklar)
# async def ichimlik_func(message: Message, state: FSMContext):
#     await state.update_data(ichimliklar=message.text)
#     data = await state.get_data()
#     await message.answer(text=f"Siz {data['taomlar']} va {data['ichimliklar']} tanladingiz!")
#     await state.clear()
#
# async def main():
#     await dp.start_polling(bot)
#
# if __name__ == "__main__":
#     asyncio.run(main())