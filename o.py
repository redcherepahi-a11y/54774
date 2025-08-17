import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import Command

TOKEN = "7525575267:AAE2hM3n7FGPMoSmAie6TvhnTYU1yvlcM7I"
bot = Bot(token=TOKEN)
dp = Dispatcher()


# Функция для создания клавиатуры
def get_main_keyboard():
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🏛️ ВСТУПИТЬ В БАЗУ 🏛️")],
            [KeyboardButton(text="DLC📚"), KeyboardButton(text="❓ FAQ ❓")]
        ],
        resize_keyboard=True
    )
    return keyboard


# Функция для создания инлайн-кнопки с ссылкой на канал
def get_join_button():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="ВСТУПИТЬ В БАЗУ", url="https://t.me/BazaArsenaMark")]
        ]
    )
    return keyboard


# Функция экранирования текста для MarkdownV2
def escape_markdown(text: str) -> str:
    reserved_chars = r"_[]()~`>#+-=|{}.!"
    return "".join(f"\\{char}" if char in reserved_chars else char for char in text)


# Обработчик команды /start
@dp.message(Command("start"))
async def start_handler(message: Message):
    disclaimer_text = escape_markdown(
        "❗️ Дисклеймер ❗️\n\n"
        "Все видео, размещенные в этом канале, взяты из открытых источников или из базы Арсена Маркаряна. "
        "Мы не претендуем на авторские права на эти материалы. Канал создан исключительно для информационных целей и удобства подписчиков. "
        "Для полного ознакомления и погружения в творчество Арсена можно подписаться на его «оригинальную базу» (полную *копию* можно приобрести в DLC).\n\n"
        "Благодарим за понимание!"
    )

    await message.answer(disclaimer_text, parse_mode="MarkdownV2")

    # Отправляем меню с кнопками
    await message.answer(
        escape_markdown("*МЕНЮ* \n\n"),
        reply_markup=get_main_keyboard(),
        parse_mode="MarkdownV2"
    )


# Обработчики кнопок
@dp.message(lambda message: message.text.strip() == "🏛️ ВСТУПИТЬ В БАЗУ 🏛️")
async def enter_database(message: Message):
    await message.answer(escape_markdown("*ЖМИ*"), reply_markup=get_join_button(), parse_mode="MarkdownV2")


@dp.message(lambda message: message.text.strip() == "DLC📚")
async def dlc_info(message: Message):
    await message.answer(
        escape_markdown(
            "🔥  *КОПИЯ БАЗЫ ЗА 500₽ — НАВСЕГДА* 🔥\n\n"
            "Теперь весь архив эфиров, подкастов и материалов в одном месте. *Без ограничений, без потерь, без привязки ко времени*.\n\n"
            "💰 *Всего 500₽ — и у тебя полный доступ.*\n\n"
            "Ты можешь продолжать ждать и упускать ценную информацию. *А можешь взять её прямо сейчас и использовать в своих целях. Выбор за тобой.*\n\n"
            "✉️ *Пиши сюда, чтобы получить:* @cvbshgs"
        ),
        parse_mode="MarkdownV2"
    )


@dp.message(lambda message: message.text.strip() == "❓ FAQ ❓")
async def faq(message: Message):
    await message.answer(
        escape_markdown(
            "📌 *Раздел FAQ* 📌\n\n"
            "*Что за контент размещён в канале?*\n"
            "В канале собраны подкасты, видео и статьи Арсена Маркаряна, доступные в открытом доступе, включая материалы о биохакинге, политике, финансах и философии. "
            "Также есть популярные курсы Арсена из закрытой базы.\n\n"
            "*Это официальный канал Арсена Маркаряна?*\n"
            "Нет, этот канал создан для информационных целей и удобства подписчиков. Мы не претендуем на авторские права. "
            "Для полного погружения в творчество Арсена рекомендуем подписаться на его «оригинальную базу».\n\n"
            "*Где можно найти раздел с полезными материалами?*\n"
            "Используйте навигацию или поиск по тегам, чтобы найти интересующий вас раздел.\n\n"
            "*Как работает поиск в канале?*\n"
            "Вы можете вручную искать материалы через теги или воспользоваться навигацией."
        ),
        parse_mode="MarkdownV2",
        disable_web_page_preview=True
    )


async def main():
    print("Бот запущен!")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())