import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

# Вставь сюда свой токен, полученный от @BotFather
TOKEN = "8761414544:AAHALJ5aZetp2aEGUys1inaT0U6DmH8Qw_o"

# Настройка логирования, чтобы видеть ошибки в консоли
logging.basicConfig(level=logging.INFO)

# Инициализация бота и диспетчера
bot = Bot(token=TOKEN)
dp = Dispatcher()

# Обработчик команды /start
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("Привет! Я эхо-бот. Напиши мне что-нибудь, и я повторю.")

# Обработчик любого текстового сообщения (Эхо)
@dp.message()
async def echo_handler(message: types.Message):
    try:
        # Просто отправляем текст пользователя обратно
        await message.send_copy(chat_id=message.chat.id)
    except TypeError:
        # Если прислали что-то, что нельзя скопировать (например, стикер без текста)
        await message.answer("Я умею повторять только сообщения!")

# Запуск процесса опроса (polling)
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())