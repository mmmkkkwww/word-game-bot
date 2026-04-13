import random
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message

from config import BOT_TOKEN
from keyboards import get_menu, game_keyboard
from morph_config import is_valid_word
from words import new_letters, contains_letters_exact

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

user_data = {}
N = None

# ---------- xендлеры ----------
@dp.message(Command('start'))
async def process_start_command(message: Message):
    user_id = message.from_user.id
    if user_id not in user_data:
        user_data[user_id] = {'letters': None}
    await message.answer(
        "🎮 Привет! Я бот для тренировки словарного запаса.\n"
        "Я даю две или три случайные буквы - твоя задача придумать слово, содержащее их!\n"
        "Нажми '💡 Новое слово!' чтобы начать.",
        reply_markup=get_menu()
    )

@dp.message(Command('support'))
async def process_support_command(message: Message):
    await message.answer(
        'По вопросам работы бота пишите на почту:\nmosrlomd@gmail.com',
        reply_markup=get_menu()
    )

@dp.message(Command('help'))
async def process_help_command(message: Message):
    help_text = (
        "📖 <b>Правила игры:</b>\n"
        "1. Я даю две или три случайные буквы\n"
        "2. Ты придумываешь слово, содержащее эти буквы\n"
        "3. Можно запросить новые буквы кнопкой '💡 Новое слово!'\n\n"
        "📝 <b>Важно:</b>\n"
        "- Используются только существительные в единственном числе\n"
        "- Принимаются только слова на русском языке"
    )
    await message.answer(help_text, parse_mode='HTML', reply_markup=get_menu())

@dp.message(F.text == '🛠 Поддержка')
async def support(message: Message):
    await process_support_command(message)

@dp.message(F.text == '❓ Помощь')
async def help_command(message: Message):
    await process_help_command(message)

@dp.message(F.text == '🛑 Стоп')
async def stop(message: Message):
    await message.answer(
        "🌟 Отличная игра! Буду ждать тебя снова!\n\n"
        "Если захочешь сыграть нажми /start"
    )

@dp.message(F.text == '🔙 Назад')
async def back(message: Message):
    await process_start_command(message)

@dp.message(F.text == '💡 Новое слово! (2 буквы)')
async def new_word_2(message: Message):
    user_id = message.from_user.id
    if user_id not in user_data:
        user_data[user_id] = {'letters': None}

    letter1, letter2 = new_letters(2)
    user_data[user_id]['letters'] = [letter1, letter2]
    global N
    N = 2

    await message.answer(
        f'🔠 <b>Новые буквы:</b> {letter1} и {letter2}\n\n'
        f'Придумай слово, содержащее обе эти буквы и отправь его мне в чат!',
        parse_mode='HTML',
        reply_markup=game_keyboard()
    )

@dp.message(F.text == '💡 Новое слово! (3 буквы)')
async def new_word_3(message: Message):
    user_id = message.from_user.id
    if user_id not in user_data:
        user_data[user_id] = {'letters': None}

    letter1, letter2, letter3 = new_letters(3)
    user_data[user_id]['letters'] = [letter1, letter2, letter3]
    global N
    N = 3

    await message.answer(
        f'🔠 <b>Новые буквы:</b> {letter1}, {letter2} и {letter3}\n\n'
        f'Придумай слово, содержащее три эти буквы и отправь его мне в чат!',
        parse_mode='HTML',
        reply_markup=game_keyboard()
    )

@dp.message(F.text)
async def check_word(message: Message):
    user_id = message.from_user.id
    if user_id not in user_data or user_data[user_id].get('letters') is None:
        return

    word = message.text.strip().upper()

    if len(word) < 3:
        await message.answer("❌ Слишком короткое слово! Минимум 3 буквы.")
        return

    if not all(c in 'АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ' for c in word):
        await message.answer("❌ Слово должно содержать только русские буквы!")
        return

    if not is_valid_word(word.lower()):
        await message.answer(
            '❌ Такого слова нет в русском языке или оно не в единственном числе!'
        )
    else:
        if N == 2:
            letter1, letter2 = user_data[user_id]['letters']
            if contains_letters_exact(word, [letter1, letter2]):
                await message.answer(
                    f'✅ Правильно! Слово "{message.text}" содержит буквы {letter1} и {letter2}!',
                    reply_markup=game_keyboard()
                )
                await new_word_2(message)
            else:
                await message.answer(
                    f'❌ Неверно! Слово должно содержать обе буквы: {letter1} и {letter2}.\n'
                    f'Попробуй еще раз или запроси новые буквы.',
                    reply_markup=game_keyboard()
                )
        elif N == 3:
            letter1, letter2, letter3 = user_data[user_id]['letters']
            if contains_letters_exact(word, [letter1, letter2, letter3]):
                await message.answer(
                    f'✅ Правильно! Слово "{message.text}" содержит буквы {letter1}, {letter2} и {letter3}!',
                    reply_markup=game_keyboard()
                )
                await new_word_3(message)
            else:
                await message.answer(
                    f'❌ Неверно! Слово должно содержать все три буквы: {letter1}, {letter2} и {letter3}.\n'
                    f'Попробуй еще раз или запроси новые буквы.',
                    reply_markup=game_keyboard()
                )

if __name__ == '__main__':
    dp.run_polling(bot)
