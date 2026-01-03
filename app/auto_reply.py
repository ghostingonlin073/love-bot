import random
from datetime import datetime, timedelta

AUTO_REPLIES = [
    "💌 {name} сейчас, возможно, занята, но обязательно ответит ❤️",
    "🌸 {name} мысленно рядом с тобой.",
    "🫶 {name} обязательно улыбнётся, прочитав это.",
    "✨ Любовь терпелива. {name} ответит.",
    "💞 {name} скоро даст о себе знать.",
]

last_activity = {}

def mark_active(uid):
    last_activity[uid] = datetime.now()

def should_reply(uid):
    last = last_activity.get(uid)
    if not last:
        return True
    return datetime.now() - last > timedelta(hours=6)

def auto_text(name):
    return random.choice(AUTO_REPLIES).format(name=name)
