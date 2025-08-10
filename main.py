import asyncio
from private_config import bot, dp
from handlers import router

dp.include_router(router=router)


async def run_bot():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(run_bot())


