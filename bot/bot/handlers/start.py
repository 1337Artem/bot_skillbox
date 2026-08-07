from ..api_client import register_user

def register(bot):
    @bot.message_handler(commands=["start"])
    def start_command(message):
        tg_user = message.from_user
        register_user(
            telegram_id=str(tg_user.id),
            username=tg_user.username,
        )
        bot.reply_to(
            message,
            f"Привет, {tg_user.username or 'пользователь'}!\n"
            "Я бот для трекинга привычек.\n"
            "Команды:\n"
            "/add_habit — добавить привычку\n"
            "/habits — список привычек\n"
            "/track_habit — отметить выполнение\n"
            "/habit_stats — статистика"
        )