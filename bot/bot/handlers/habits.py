from ..api_client import get_my_habits, create_habit

TOKEN_STORAGE = {}  

def register(bot):
    @bot.message_handler(commands=["add_habit"])
    def add_habit(message):
        bot.send_message(message.chat.id, "Введите название новой привычки:")
        bot.register_next_step_handler(message, process_habit_name)

    def process_habit_name(message):
        habit_name = message.text
        bot.send_message(message.chat.id, "Введите описание (или пропустите):")
        bot.register_next_step_handler(message, lambda m: process_habit_description(m, habit_name))

    def process_habit_description(message, habit_name):
        habit_description = message.text if message.text != "пропустить" else None

        bot.send_message(message.chat.id, f"Привычка «{habit_name}» добавлена (демо).")

    @bot.message_handler(commands=["habits"])
    def view_habits(message):
        bot.send_message(message.chat.id, "Список привычек (демо): пока пусто.")