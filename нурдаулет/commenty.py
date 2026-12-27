# ТЕЛЕГРАМ БОТ
class Agent:
    def __init__(self, name, codename, level):
        self.name = name
        self.codename = codename
        self.level = level
        self.missions_received = 0
    def get_status(self):
        return (f"Агент {self.codename}\n"
                f"Имя: {self.name}\n"
                f"Уровень доступа : {self.level}")
agent = Agent("Оля", "NOVA", 2)
missions = [
    "Проверьте связь со штабом.",
    "Соберите информацию о цели.",
    "Доложите о выполнении задания.",
]

keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
keyboard.add(types.KeyboardButton("Получать миссию "), types.KeyboardButton("Профиль агента "))
keyboard.add(types.KeyboardButton("Помощь"))

@bot.message_handler(content_types=["text"])
def handle_text(message):
    if message.text == "Получать миссии":
        bot.send_message(message.chat.id, random.choise(missions))
    elif message.text == "Профиль агента":
        bot.send_message(message.chat.id, f"Агент: {message.from_user.first_name}\nСтатус: на связи")
    elif message.text == "Помощь":
        bot.send_message(message.chat.id, "Нажимай кнопки внизу экрана чтобы управлять ботом")
    else:
        bot.send_message(message.chat.id, "Не понимаю Воспользуйся кнопками")
@bot.message_handler(commands=["start"])
def start(message):
    name = message.from_user.first_name
    bot.send_message(message.chat.id, f"Приветсвую, {name} Я бот <Агент 0> Напиши /help чтобы увидеть команды", reply_markup= keyboard)
@bot.message_handler(commands=["help"])
def help_command(message):
    text = ("Команды штаба :\n"
            "/start - приветсвие\n"
            "/help - Список команд\n"
            "/status - Информации об агентов")
    bot.send_message(message.chat.id, text)
@bot.message_handler(commands=["status"])
def status(message):
    bot.send_message(message.chat.id, agent.get_status())

@bot.message_handler(commands=["mission"])
def mission(message):
    agent.missions_received += 1
    task = random.choice(missions)
    bot.send_message(
        message.chat.id,
        f"Твоя миссия №{agent.missions_received}:\n{task}",
    )
@bot.message_handler(content_types=["text"])
def unknown(message):
    bot.send_message(message.chat.id, "Не понимаю эту команду. Напиши /help")
print("Бот запущен")
bot.infinity_polling()