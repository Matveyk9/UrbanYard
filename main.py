from aiogram import Dispatcher, Bot
import asyncio
from handlers.handler_start import start_router
from handlers.handler_admin import admin_router
import os
from base import create_base
from dotenv import load_dotenv


async def main():
    
    await create_base()
    
    load_dotenv()
    
    bot = Bot(os.getenv('TOKEN_BOT'))
    
    dp = Dispatcher()
    
    dp.include_routers(start_router, admin_router)
    
    await bot.delete_webhook(drop_pending_updates=True)
    
    await dp.start_polling(bot)


if __name__ == "__main__":
    
    asyncio.run(main())