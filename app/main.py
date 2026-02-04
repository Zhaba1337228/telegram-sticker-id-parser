import asyncio
from aiogram import Bot, Dispatcher
from app.config import load_settings
from app.handlers.echo import router


async def main() -> None:
    settings = load_settings()
    bot = Bot(token=settings.bot_token)
    dp = Dispatcher()
    dp.include_router(router)

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
