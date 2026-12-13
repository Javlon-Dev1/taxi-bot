from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup
from taxi_api.models import User

def get_language_keyboard():
    languages = [
    (User.Language.UZ, "🇺🇿 O‘zbek"),
    (User.Language.RU, "🇷🇺 Русский"),
    (User.Language.EN, "🇬🇧 English"),
]
    keyboard = []
    for i, j in languages:
        keyboard.append([InlineKeyboardButton(text=j, callback_data=i)])
    return InlineKeyboardMarkup(inline_keyboard=keyboard)

def get_phone_number_keyboard():
    keyboard = [
        [KeyboardButton(text='Telefon raqamni ulashish', request_contact=True)]
    ]
    return ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True)