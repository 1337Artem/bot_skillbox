import os
import httpx
import asyncpg

BOT_API_URL = os.getenv("BOT_API_URL", "http://fastapi:8000")
BOT_TOKEN = os.getenv("BOT_TOKEN")
DB_URL = os.getenv("DB_URL")

HEADERS = {"X-Bot-Token": BOT_TOKEN} if BOT_TOKEN else {}

async def send_daily_reminders():
    # Получаем список telegram_id пользователей
    conn = await asyncpg.connect(DB_URL)
    rows = await conn.fetch("SELECT telegram_id FROM users")
    telegram_ids = [r["telegram_id"] for r in rows]
    await conn.close()

    # Для каждого пользователя формируем сообщение
    # В реальном проекте — запрос к API за списком привычек
    async with httpx.AsyncClient() as client:
        for tg_id in telegram_ids:
            text = (
                "Напоминание: не забудьте отметить выполнение привычек за сегодня!\n"
                "Используйте команду /track_habit в боте."
            )
            # Отправка через Telegram Bot API напрямую
            await client.post(
                f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
                json={
                    "chat_id": tg_id,
                    "text": text,
                },
            )