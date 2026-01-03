from aiogram import Router, types, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from app.config import *
from app.messages import *
from app.auto_reply import *

router = Router()

class ChatState(StatesGroup):
    text = State()
    photo = State()

kb = types.ReplyKeyboardMarkup(
    keyboard=[
        [types.KeyboardButton(text="💌 Я скучаю")],
        [types.KeyboardButton(text="💬 Написать")],
        [types.KeyboardButton(text="📸 Фото")],
        [types.KeyboardButton(text="⏳ Осталось")],
    ],
    resize_keyboard=True
)

cancel = types.ReplyKeyboardMarkup(
    keyboard=[[types.KeyboardButton(text="❌ Отмена")]],
    resize_keyboard=True
)

def partner(uid):
    return BRIDE_ID if uid == GROOM_ID else GROOM_ID

def pname(uid):
    return BRIDE_NAME if uid == GROOM_ID else GROOM_NAME

@router.message(Command("start"))
async def start(m: types.Message):
    if m.from_user.id not in (GROOM_ID, BRIDE_ID):
        await m.answer("⛔ Только для двоих ❤️")
        return
    mark_active(m.from_user.id)
    await m.answer("💞 Я ваш личный бот любви", reply_markup=kb)

@router.message(F.text == "💬 Написать")
async def write(m, s: FSMContext):
    mark_active(m.from_user.id)
    await s.set_state(ChatState.text)
    await m.answer("💌 Напиши сообщение", reply_markup=cancel)

@router.message(ChatState.text, F.text)
async def send(m, s):
    mark_active(m.from_user.id)
    r = partner(m.from_user.id)
    await m.bot.send_message(r, f"💌 От {m.from_user.first_name}:\n\n{m.text}")
    await m.answer("❤️ Отправлено", reply_markup=kb)
    if should_reply(r):
        await m.answer(auto_text(pname(m.from_user.id)))
    await s.clear()

@router.message(F.text == "📸 Фото")
async def photo(m, s):
    mark_active(m.from_user.id)
    await s.set_state(ChatState.photo)
    await m.answer("📸 Отправь фото", reply_markup=cancel)

@router.message(ChatState.photo, F.photo)
async def send_photo(m, s):
    mark_active(m.from_user.id)
    r = partner(m.from_user.id)
    await m.bot.send_photo(r, m.photo[-1].file_id, caption=m.caption or "💞 Фото от любимого")
    await m.answer("📸 Отправлено", reply_markup=kb)
    await s.clear()

@router.message(F.text == "💌 Я скучаю")
async def miss(m):
    mark_active(m.from_user.id)
    await m.answer(miss_text())

@router.message(F.text == "⏳ Осталось")
async def left(m):
    mark_active(m.from_user.id)
    await m.answer(
        f"⏳ До встречи: {days_left(MEET_DATE)} дней\n"
        f"💍 До свадьбы: {days_left(WEDDING_DATE)} дней"
    )

@router.message(F.text == "❌ Отмена")
async def cancel_all(m, s):
    await s.clear()
    await m.answer("👌 Отменено", reply_markup=kb)
