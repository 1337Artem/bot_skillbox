import os
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
import asyncio

from .notification_job import send_daily_reminders

REMINDER_TIME = os.getenv("REMINDER_TIME", "20:00")
hour, minute = map(int, REMINDER_TIME.split(":"))

scheduler = AsyncIOScheduler()

scheduler.add_job(
    send_daily_reminders,
    CronTrigger(hour=hour, minute=minute),
    id="daily_reminder",
)

if __name__ == "__main__":
    scheduler.start()
    try:
        asyncio.get_event_loop().run_forever()
    except (KeyboardInterrupt, SystemExit):
        scheduler.shutdown()