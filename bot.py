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
async def command_start(message: types.Message):
  await message.answer(f'Привет, {message.from_user.first_name}! Я — антиспам-бот, который поможет справиться со спамом в твоём чате. Чтобы я смог это сделать, нужно добавить меня в чат как участника и дать мне права администратора.')

async def main():
  await dp.start_polling(bot)

if __name__ == "__main__":
  asyncio.run(main())
