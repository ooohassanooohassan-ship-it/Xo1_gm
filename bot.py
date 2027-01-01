import json
import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import WebAppInfo, InlineKeyboardMarkup, InlineKeyboardButton

# ================= بياناتك التي يجب وضعها هنا =================
BOT_TOKEN = "ضع_توكن_البوت_من_BotFather_هنا"
ADMIN_ID = 123456789  # ضع رقم الـ ID الخاص بحسابك الشخصي هنا (أرقام فقط)
WEBAPP_URL = "https://github.io"  # ضع رابط GitHub Pages الخاص بك هنا
# ===============================================================

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start_cmd(message: types.Message):
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="⚽ افتح تطبيق التوقعات الآن", web_app=WebAppInfo(url=WEBAPP_URL))]
    ])
    await message.answer(
        "أهلاً بك في بوت توقعات المباريات! 🏆\n\nاضغط على الزر بالأسفل لفتح التطبيق، لف العجلة المجانية، وابدأ التوقع:",
        reply_markup=keyboard
    )

# استقبال البيانات القادمة من صفحة الويب (Web App)
@dp.message(F.web_app_data)
async def handle_webapp_data(message: types.Message):
    data = json.loads(message.web_app_data.data)
    user = message.from_user
    user_info = f"👤 المستخدم: {user.full_name} (@{user.username or 'بدون معرف'})\n🆔 ID: `{user.id}`"

    if data.get("type") == "deposit":
        msg = (
            f"💰 **طلب إيداع جديد!**\n\n{user_info}\n"
            f"📦 الباقة: {data.get('pkg')}\n"
            f"🧾 رقم العملية: `{data.get('tx')}`"
        )
        await bot.send_message(ADMIN_ID, msg, parse_mode="Markdown")
        await message.answer("✅ تم استلام طلب الإيداع بنجاح وجاري مراجعته.")

    elif data.get("type") == "withdraw":
        msg = (
            f"💸 **طلب سحب أرباح جديد!**\n\n{user_info}\n"
            f"💳 الطريقة: {data.get('mth')}\n"
            f"🔢 النقاط: {data.get('pts')} نقطة\n"
            f"📥 الحساب/الرقم: `{data.get('acc')}`"
        )
        await bot.send_message(ADMIN_ID, msg, parse_mode="Markdown")
        await message.answer("✅ تم إرسال طلب السحب للإدارة بنجاح.")

    elif data.get("type") == "bet":
        msg = (
            f"🎯 **توقع جديد!**\n\n{user_info}\n"
            f"⚽ المباراة: {data.get('m')}\n"
            f"📌 التوقع: {data.get('p')}"
        )
        await bot.send_message(ADMIN_ID, msg, parse_mode="Markdown")

async def main():
    print("البوت يعمل الآن...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
