from datetime import datetime
from asyncio import sleep
from aiogram import Bot


async def cron(bot: Bot):
    while True:
        now = datetime.now()
        await sleep(10)
        if now.hour == 15 and now.minute == 0 and now.second == 0:
            with open("users_ids.txt", "r") as f:
                for user in f:
                    id, text = user.split("-")
                    await bot.send_message(
                        chat_id=id,
                        text = f"Не забудьте про вашу задачу: \n\n {text}"
                    )


