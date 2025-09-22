import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

# Токен бери из переменной окружения или прямо вставь строкой
API_TOKEN = "8376013708:AAHOrmhgmbMUPqgPOMX0OwM0R52-LaiPkWI"

# Создаём бота и диспетчер
bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# Обработчик команды /start
@dp.message(Command("start"))
async def start_cmd(message: types.Message):
    await message.answer("Привіт! 👋")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
