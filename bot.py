import os
from dotenv import load_dotenv

# Загружаем переменные из .env в окружение.
load_dotenv()

# Получаем токен.
token = os.getenv("bot_token")
