import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from config import BOT_TOKEN
from routers import menu, youtube, qrcode

logging.getLogger("aiogram").setLevel(logging.CRITICAL)

dp = Dispatcher(storage=MemoryStorage())

dp.include_router(menu.router)
dp.include_router(youtube.router)
dp.include_router(qrcode.router)
# 🔥 убрали: dp.include_router(vk_music.router)

async def main():
    bot = Bot(token=BOT_TOKEN)
    print("✅ Бот запущен!")
    print("📦 Роутеры: menu, youtube, qrcode")
    print("🛑 Ctrl+C для остановки\n")
    
    try:
        await dp.start_polling(bot)
    except KeyboardInterrupt:
        print("\n⏹ Остановка...")
    finally:
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(main())