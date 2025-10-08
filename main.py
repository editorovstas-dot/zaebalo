import requests
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
import asyncio
import os

BOT_TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

def get_usd_rub():
    url = "https://www.cbr-xml-daily.ru/daily_json.js"
    data = requests.get(url).json()
    usd_rate = data["Valute"]["USD"]["Value"]
    return usd_rate

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer("💰 Привет! Я покажу актуальный курс доллара к рублю.\nНапиши /usd чтобы узнать курс.")

@dp.message(Command("usd"))
async def usd(message: types.Message):
    try:
        rate = get_usd_rub()
        await message.answer(f"💵 1 доллар = {rate:.2f} ₽ по данным ЦБ РФ")
    except Exception:
        await message.answer("⚠️ Не удалось получить курс. Попробуй позже.")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
