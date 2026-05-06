from aiogram import Bot, Dispatcher
from asyncio import run
from configs.config import BOT_TOKEN
from handlers.start import router as start_router





async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    dp.include_router(start_router)


    await dp.start_polling(bot)



print(f'[LOG] Бот запущен.')
if __name__ == '__main__':
    run(main()) # запускает цикла событий(dispatcher)