import asyncio, logging
from aiogram import Bot, Dispatcher
from config.settings import token
from handlers.top import rt as top
from handlers.animatsiya import rt as animatsiya
from handlers.start import rt as start
from handlers.aniqla import router as aniqla
from handlers.vaqt import router as vaqt
from handlers.all import rt as all
from handlers.test import router


dp = Dispatcher()

async def main():
    bot = Bot(token)
    # dp.include_router(start)
    # dp.include_router(aniqla)
    # dp.include_router(vaqt)
    # dp.include_router(all)
    dp.include_router(top)
    dp.include_router(animatsiya)

    # dp.include_router(router)
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        logging.basicConfig(level=logging.INFO)
        asyncio.run(main())
    except KeyboardInterrupt:
        print("botni o'zingiz to'xtatdingiz")
    except RuntimeError:
        print("bir xil router bor")

