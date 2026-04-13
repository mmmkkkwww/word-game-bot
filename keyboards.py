from aiogram.utils.keyboard import ReplyKeyboardBuilder
from aiogram.types import KeyboardButton

def get_menu():
    builder = ReplyKeyboardBuilder()
    builder.row(
        KeyboardButton(text='💡 Новое слово! (2 буквы)'),
        KeyboardButton(text='💡 Новое слово! (3 буквы)')
    )
    builder.row(
        KeyboardButton(text='❓ Помощь'),
        KeyboardButton(text='🛠 Поддержка')
    )
    return builder.as_markup(resize_keyboard=True)

def game_keyboard():
    builder = ReplyKeyboardBuilder()
    builder.row(
        KeyboardButton(text='💡 Новое слово! (2 буквы)'),
        KeyboardButton(text='💡 Новое слово! (3 буквы)')
    )
    builder.row(
        KeyboardButton(text='🔙 Назад'),
        KeyboardButton(text='🛑 Стоп')
    )
    return builder.as_markup(resize_keyboard=True)
