import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import KeyboardButton, ReplyKeyboardMarkup, InlineKeyboardButton, InlineKeyboardMarkup

# توکن رباتت
BOT_TOKEN = "8322722671:AAEbI8OapNJR1Z0tJlkcStXT9ipS9oNcEbE"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# لینک گروه‌های واقعی – حتماً جایگذاری کن
group_links = {
    "ادبیات": "https://t.me/+71ZwjKDd7jAzZWE0",    # لینک واقعی گروه فیزیک
    "انگلیسی":   "https://t.me/+eTRhZPFrhFo4Y2M8",
    "دینی":  "https://t.me/+ngnkz1wErBg2NzFk",
    "عربی":   "https://t.me/+0Mq-o9GCmcwwYWE0",
}
# دکمه ثابت پایین صفحه
def get_main_keyboard():
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="گروه‌ها 📚")]
        ],
        resize_keyboard=True,
        one_time_keyboard=False
    )
    return keyboard

# لیست گروه‌ها با لینک مستقیم
def get_groups_list():
    keyboard = [
        [InlineKeyboardButton(text="📖 ادبیات", url=group_links["ادبیات"])],
        [InlineKeyboardButton(text="🇬🇧 انگلیسی", url=group_links["انگلیسی"])],
        [InlineKeyboardButton(text="🕌 دینی", url=group_links["دینی"])],
        [InlineKeyboardButton(text="🌙 عربی", url=group_links["عربی"])],
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)

# وقتی روی دکمه "گروه‌ها 📚" کلیک کرد
@dp.message(lambda message: message.text == "گروه‌ها 📚")
async def show_groups(message: types.Message):
    await message.answer(
        "لیست گروه‌های درسی:\n\n"
        "روی هر کدوم کلیک کن تا مستقیم وارد گروه بشی 👇",
        reply_markup=get_groups_list()
    )

# وقتی /start زد
@dp.message(Command("start"))
async def start_command(message: types.Message):
    await message.answer(
        "سلام! 📚\n"
        "برای دیدن گروه‌های درسی، دکمه پایین صفحه رو بزن:",
        reply_markup=get_main_keyboard()
    )

# هر پیام دیگه‌ای که فرستاد
@dp.message()
async def any_message(message: types.Message):
    await message.answer(
        "برای دسترسی به گروه‌ها، دکمه زیر رو بزن 👇",
        reply_markup=get_main_keyboard()
    )

async def main():
    print("ربات شروع شد – همه چیز آماده‌ست! VPN روشن باشه")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())