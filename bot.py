# Импортируем необходимые библиотеки.
import os
from dotenv import load_dotenv
import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart, ChatMemberUpdatedFilter, LEFT, MEMBER
from aiogram.enums import ChatType
from aiogram.types import ChatPermissions, ChatMemberUpdated, InlineKeyboardButton, InlineKeyboardMarkup

# Загружаем переменные из .env в окружение.
load_dotenv()

# Получаем токен.
token = os.getenv("bot_token")

# Инициализируем бота и диспетчера.
bot = Bot(token=token)
dp = Dispatcher()

# Реакция бота на команду /start — объяснение своих функций.
@dp.message(CommandStart(), F.chat.type == ChatType.PRIVATE)
async def command_start(message: types.Message):
  await message.answer(f'Привет, {message.from_user.first_name}! Я — антиспам-бот, который поможет справиться со спамом в твоём чате. Чтобы я смог это сделать, нужно добавить меня в чат как участника и дать мне права администратора.')

# Создаём кнопку, на которую нужно нажать пользователю, чтобы подтвердить, что он человек.
button = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text='Я не бот.', callback_data='')]])

# Реакция бота на нового участника в чате.
@dp.chat_member(ChatMemberUpdatedFilter(member_status_changed = LEFT >> MEMBER))
async def checking_user(event: ChatMemberUpdated):
  user = event.new_chat_member.user
  await bot.restrict_chat_member(chat_id=event.chat.id, user_id=user.id, permissions=ChatPermissions(can_send_messages=False), until_date=time)
  await bot.send_message(chat_id=event.chat.id, text=f'{user.mention_html()}, добро пожаловать в чат. Перед тем, как написать своё первое сообщение, я должен убедиться, что Вы не бот.', parse_mode='HTML', reply_markup=button)

async def main():
  # Сбрасываем очередь старых событий, чтобы бот отвечал только на новые.
  await bot.delete_webhook(drop_pending_updates=True)
  await dp.start_polling(bot, allowed_updates=["message", "chat_member", "callback_query"]) # Разрешаем боту получать сведения о новых участниках чата.

if __name__ == "__main__":
  asyncio.run(main())
