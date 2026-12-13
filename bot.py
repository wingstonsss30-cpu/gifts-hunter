
import asyncio
import os

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from aiogram.utils.keyboard import InlineKeyboardBuilder
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
OWNER_ID = 1509761769

bot = Bot(token=TOKEN)
dp = Dispatcher()


def menu():
    kb = InlineKeyboardBuilder()
    buttons = [
        ("🔎 Мониторинг", "monitor"),
        ("🎁 Коллекции", "collections"),
        ("⭐ Избранное", "favorites"),
        ("🏪 Маркетплейсы", "markets"),
        ("⚙️ Фильтры", "filters"),
        ("🚀 Скорость сканирования", "speed"),
        ("📊 Статистика", "stats"),
        ("📜 История", "history"),
        ("❓ Помощь", "help"),
    ]
    for title, callback in buttons:
        kb.button(text=title, callback_data=callback)
    kb.adjust(2)
    return kb.as_markup()


@dp.message(Command("start"))
async def start(message: Message):
    if message.from_user.id != OWNER_ID:
        await message.answer("⛔ Доступ закрыт.")
        return

    await message.answer(
        "🎁 GIFTS HUNTER\n\n"
        "Персональный сканер Telegram NFT Gifts.\n"
        "Здесь будут настройки мониторинга и поиск выгодных лотов.",
        reply_markup=menu()
    )


@dp.callback_query()
async def buttons(callback: CallbackQuery):
    if callback.from_user.id != OWNER_ID:
        await callback.answer("Доступ закрыт", show_alert=True)
        return

    sections = {
        "monitor": "🔎 Мониторинг\n\nНастройка сканирования появится здесь.",
        "collections": "🎁 Коллекции\n\nЗдесь будет поиск и выбор коллекций и моделей.",
        "favorites": "⭐ Избранное\n\nЗдесь будут сохранённые коллекции и модели.",
        "markets": "🏪 Маркетплейсы\n\nTonnel, Portals, MRKT, Getgems и официальный рынок Telegram.",
        "filters": "⚙️ Фильтры\n\nПорог скидки: 5% ниже флора модели.",
        "speed": "🚀 Скорость\n\nНастройка частоты сканирования появится здесь.",
        "stats": "📊 Статистика\n\nЗдесь будут найденные предложения и скидки.",
        "history": "📜 История\n\nЗдесь будут последние уведомления.",
        "help": "❓ Gifts Hunter\n\nПерсональный бот для поиска выгодных NFT-подарков.",
    }

    text = sections.get(callback.data)
    if text:
        await callback.message.edit_text(text, reply_markup=menu())
    await callback.answer()


async def main():
    if not TOKEN:
        raise RuntimeError("Не задан BOT_TOKEN в переменных окружения.")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
