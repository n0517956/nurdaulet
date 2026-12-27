
from email.mime import text
import json
from datetime import datetime

import telebot
from openai import OpenAI
from telebot import types

from config import GEMINI_API_KEY, TELEGRAM_TOKEN

FILE_NAME = "ai-missions.json"

bot = telebot.TeleBot(TELEGRAM_TOKEN)
client = OpenAI(
    api_key=GEMINI_API_KEY,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
keyboard.add(types.KeyboardButton("Получить миссию"), types.KeyboardButton("Статус агента"))
keyboard.add(types.KeyboardButton("Помощь"), types.KeyboardButton("Начать диалог"))

def ask_ai(promt):
    response = client.chat.completions.create(
        model="gemini-3.5-flash-lite",
        messages=[
            {"role": "system", "content": "Ты учитель по Python , Ты все знаешь про это , даешь знание ученикам по полному обьясняешь все и даешь примеры , даешь задание ученикам и проверяешь ответы."
                                          "Отвечай кратко, ясно и по делу. Не используй лишние слова. На русском языке."},
            {"role": "user", "content": promt}
        ]
    )
    return response.choices[0].message.content


def load_missions():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_mission(agent_name, text):
    missions = load_missions()
    missions.append({
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "agent": agent_name,
        "mission": text
    })
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(missions, f, ensure_ascii=False, indent=4)


def send_ai_mission(message):
    bot.send_message(message.chat.id, "Учитель готовит для тебя новую задание...")
    try:
        text = ask_ai("Сгенерируй простую задание для ученика по - Python, Задание должно быть легким.")
        save_mission(message.from_user.first_name, text)
        bot.send_message(message.chat.id, f"Твое задание:\n{text}")
    except Exception as error:
        bot.send_message(message.chat.id, f"Произошла ошибка при генерации задании: {error}")
        bot.send_message(message.chat.id, "Попробуй снова через несколько секунд.")

@bot.message_handler(content_types=["text"])
def handle_message(message):
    text = (message.text or "").strip()
    if text.startswith("/start"):
        bot.send_message(
            message.chat.id,
            "Привет! Выбери действие на клавиатуре.",
            reply_markup=keyboard,
        )
    elif text == "Получить задание":
        send_ai_mission(message)
    elif text == "Статус ученика":
        count = 0
        for item in load_missions():
            if item["agent"] == message.from_user.first_name:
                count += 1
        bot.send_message(message.chat.id, f"Ты получил {count} задание.")
    elif text == "Помощь":
        bot.send_message(message.chat.id, "Используй кнопки для взаимодействия с Учителям. Выбери 'Получить задание' для новой миссии или 'Статус ученика' для проверки твоих задание.")
    elif text == "Начать диалог":
        bot.send_message(message.chat.id, "Напиши сообщение, и я отвечу.")
    else:
        try:
            answer = ask_ai(text)
            bot.send_message(message.chat.id, answer)
        except Exception as error:
            print(f"Gemini request failed: {error}")
            bot.send_message(message.chat.id, "Не удалось получить ответ. Попробуй позже.")

print("Агент запущен.")
bot.infinity_polling()