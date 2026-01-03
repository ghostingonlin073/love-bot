import random
from datetime import date

# 💍 ОСОБЫЕ СООБЩЕНИЯ
MEETING_DAY_MESSAGE = (
    "💍 Сегодня тот самый день.\n"
    "Все расстояния остались позади.\n"
    "Сегодня вы вместе. Навсегда ❤️"
)

AFTER_MEETING_MESSAGE = (
    "❤️ Вы уже рядом.\n"
    "Пусть каждый день будет напоминанием,\n"
    "что любовь победила расстояние."
)

# 🌸 ДЛЯ НАТАЛЬИ
TEMPLATES_BRIDE = {
    0: [
        "🌸 {name}, ещё один день стал ближе к вашей встрече.\n"
        "Осталось {days} {word}. И я знаю — ты улыбаешься 💕",
        "💖 {name}, расстояние не страшно,\n"
        "когда впереди {days} {word} до объятий."
    ],
    5: [  # суббота
        "☀️ {name}, пусть этот выходной будет тёплым.\n"
        "До встречи {days} {word}. Илья рядом в мыслях 💌"
    ],
    6: [  # воскресенье
        "🌷 {name}, воскресенье создано для любви.\n"
        "До встречи {days} {word}. Скоро всё станет реальностью 💕"
    ]
}

# 🔥 ДЛЯ ИЛЬИ
TEMPLATES_GROOM = {
    0: [
        "🔥 {name}, ещё один день пройден.\n"
        "До встречи осталось {days} {word}. Ты справляешься 💪❤️",
        "💙 {name}, расстояние — это временно.\n"
        "{days} {word} — и вы рядом."
    ],
    5: [
        "☀️ {name}, выходные — значит ещё ближе.\n"
        "До встречи {days} {word}. Наталья ждёт 💕"
    ],
    6: [
        "🌤️ {name}, воскресенье.\n"
        "Самое время вспомнить, ради чего всё это.\n"
        "{days} {word} до встречи ❤️"
    ]
}

def days_word(n):
    if n % 10 == 1 and n % 100 != 11:
        return "день"
    if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14:
        return "дня"
    return "дней"

def generate_message(days, name, templates):
    if days == 0:
        return MEETING_DAY_MESSAGE
    if days < 0:
        return AFTER_MEETING_MESSAGE

    weekday = date.today().weekday()  # 0 = понедельник
    pool = templates.get(weekday) or templates.get(0)

    random.seed(date.today().toordinal())
    text = random.choice(pool)

    return text.format(
        name=name,
        days=days,
        word=days_word(days)
    )

def miss_message(name):
    return (
        f"💌 {name},\n"
        "если вдруг стало грустно — это значит,\n"
        "что любовь жива.\n"
        "Каждый день приближает вас друг к другу ❤️"
    )
