# Импортируем необходимые библиотеки.
import os
from dotenv import load_dotenv
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart

# Загружаем переменные из .env в окружение.
load_dotenv()

# Получаем токен.
token = os.getenv("bot_token")

bot = Bot(token=token)
dp = Dispatcher()

# Реакция бота на команду /start — объяснение своих функций.
@dp.message(CommandStart())
