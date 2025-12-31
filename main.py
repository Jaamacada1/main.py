import os
import random
import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo
from aiogram.filters import Command

TOKEN = os.getenv("TOKEN")  # <-- ammaan

bot = Bot(token=TOKEN)
dp = Dispatcher()

coins = {}

def add_coins(user_id, amount):
    coins[user_id] = coins.get(user_id, 0) + amount

def get_coins(user_id):
    return coins.get(user_id, 0)

random_messages = [
    "😂 Maanta qosol baa lagaa rabaa!",
    "🎲 Nasiib maantana wuu kula jiraa",
    "🔥 Random power activated!",
    "😎 Adigu waad cajiib tahay"
]

@dp.message(Command("start"))
async def start(message: Message):
    add_coins(message.from_user.id, 5)
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🎲 Random", callback_data="random")],
        [InlineKeyboardButton(
            text="🌐 Mini App",
            web_app=WebAppInfo(url="https://example.com")
        )]
    ])
    await message.answer(
        "Ku soo dhawoow 🎉 Random Fun Bot!\n"
        "Waxaad heshay 🪙 5 coins\n"
        f"Coins-kaaga: {get_coins(message.from_user.id)}",
        reply_markup=kb
    )

@dp.message(Command("random"))
async def random_fun(message: Message):
    add_coins(message.from_user.id, 1)
    await message.answer(
        random.choice(random_messages) +
        f"\n\n🪙 Coins: {get_coins(message.from_user.id)}"
    )

@dp.message(Command("dice"))
async def dice(message: Message):
    await message.answer_dice("🎲")

@dp.message(Command("coin"))
async def coin(message: Message):
    await message.answer(random.choice(["🪙 HEADS", "🪙 TAILS"]))

@dp.callback_query(F.data == "random")
async def random_button(call):
    add_coins(call.from_user.id, 1)
    await call.message.answer(
        random.choice(random_messages) +
        f"\n🪙 Coins: {get_coins(call.from_user.id)}"
    )
    await call.answer()

async def main():
    if not TOKEN:
        raise RuntimeError("TOKEN lama helin. Ku dar Environment Variable.")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
