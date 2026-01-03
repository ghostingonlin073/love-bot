import asyncio
from aiogram import Bot, Dispatcher
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from app.config import *
from app.messages import *
from app.handlers import router

async def daily(bot):
    text = daily_message(
        GROOM_NAME,
        BRIDE_NAME,
        days_left(MEET_DATE),
        days_left(WEDDING_DATE),
    )
    await bot.send_message(GROOM_ID, text)
    await bot.send_message(BRIDE_ID, text)

async def main():
    bot = Bot(BOT_TOKEN)
    dp = Dispatcher()
    dp.include_router(router)

    scheduler = AsyncIOScheduler()
    scheduler.add_job(daily, "cron", hour=SEND_HOUR, minute=SEND_MINUTE, args=[bot])
    scheduler.start()

    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
