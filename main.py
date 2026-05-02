from telegram import Update, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# SOZLAMALAR
TOKEN = "8791511157:AAH9yvo8ZjbgyX8RVHNN7ix3TuUi-TRm4sI"
ADMIN_ID = 8533821739
ORDER_CHANNEL = "@urgutcyber"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    keyboard = [
        [KeyboardButton("🖥 Kompyuter band qilish"), KeyboardButton("🍔 Food & Drinks")],
        [KeyboardButton("🏆 Turnirlar"), KeyboardButton("💎 VIP Zona")],
        [KeyboardButton("💰 Narxlar va Bonuslar"), KeyboardButton("📍 Manzil va Aloqa")],
        [KeyboardButton("📝 Shikoyat va Takliflar")]
    ]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    
    welcome_text = (
        f"👋 Assalomu alaykum, {user.first_name}!\n\n"
        "🎮 **URGUT CYBER ARENA** botiga xush kelibsiz! 🔥\n"
        "Bu yerda siz:\n"
        "🔹 Eng kuchli PC'larni band qilishingiz\n"
        "🔹 Mazali snacklar buyurtma berishingiz\n"
        "🔹 Turnirlarda qatnashishingiz mumkin! 🚀\n\n"
        "Pastdagi menyudan foydalaning 👇"
    )
    await update.message.reply_text(welcome_text, reply_markup=reply_markup, parse_mode="Markdown")

async def admin_panel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if user_id == ADMIN_ID:
        await update.message.reply_text(
            "👨‍💻 **ADMIN PANEL**\n\n"
            "Xush kelibsiz, xo'jayin! 👑\n"
            "Barcha buyurtmalar @urgutcyber kanaliga tushmoqda.\n\n"
            "Statistika: Faol foydalanuvchilar ko'paymoqda! 📈",
            parse_mode="Markdown"
        )
    else:
        await update.message.reply_text("⛔️ Kechirasiz, bu buyruq faqat bot egasi uchun!")

async def handle_messages(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    user = update.effective_user

    if text == "🖥 Kompyuter band qilish":
        await update.message.reply_text(
            "🕹 **JOY BAND QILISH**\n\n"
            "*Iltimos, ismingiz, telefoningiz va vaqtni yozing.\n*"
            "*Biz siz bilan bog'lanamiz! ✨\n\n*"
            "*Masalan:👇\n Jasur,\n+998901234567,\nsoat 20:00 da 2ta joy*",
            parse_mode="Markdown"
        )
        context.user_data['waiting_for'] = 'booking'

    elif text == "🍔 Food & Drinks":
        food_menu = (
            "😋 **MAZALI MENYU:**\n\n"
            "🥤 Coca-Cola 0.5L — 8,000 so'm\n"
            "🥤 Pepsi 0.5L — 8,000 so'm\n"
            "🥪 Sandwich (Big) — 18,000 so'm\n"
            "🍟 Chips Lays — 15,000 so'm\n"
            "⚡️ Energy Drink (Flash) — 12,000 so'm\n"
            "☕️ Kofe — 7,000 so'm\n\n"
            "Nima buyurtma qilmoqchisiz? Shunchaki yozing! 👇"
        )
        await update.message.reply_text(food_menu, parse_mode="Markdown")
        context.user_data['waiting_for'] = 'food_order'

    elif text == "🏆 Turnirlar":
        await update.message.reply_text(
            "🔥 **CYBER TURNIRLAR**\n\n"
            "🎮 **CS 2 (5x5)** — Yakshanba kuni 9:00dan 13:00gacha!\n"
            "🎮 **PUBG Mobile** — Yakshanba kuni 13:30dan 17:00gacha\n"
            "🎮 **FIFA 24** — Har juma 9:00dan 13:00gacha\n\n"
            "🏆 Sovrinlar: 3 Soat Tekin soatlar!\n\n"
            "Ro'yxatdan o'tish: @salokhiddindev 📞",
            parse_mode="Markdown"
        )

    elif text == "💎 VIP Zona":
        await update.message.reply_text(
            "👑 **VIP ZONA - PREMIUM SIFAT**\n\n"
            "🖥 RTX 4060Ti / 360Hz Monitor\n"
            "🎧 Logitech G Pro X Headset\n"
            "🖱 Razer Deathadder V3 Pro\n"
            "🛋 Maxsus yumshoq kreslolar\n\n"
            "Narxi: 22,000 so'm / soat 💸",
            parse_mode="Markdown"
        )

    elif text == "💰 Narxlar va Bonuslar":
        await update.message.reply_text(
            "📊 **NARXNOMALAR:**\n\n"
            "🔵 Standart: 10,000 so'm\n"
            "💎 VIP: 22,000 so'm\n"
            "🌙 Tungi paket: 55,000 so'm (22:00-08:00)\n\n"
            "🎁 **AKSIYA:** 5 soatga to'lov qiling va +1 soat tekinga ega bo'ling! ✨",
            parse_mode="Markdown"
        )

    elif text == "📍 Manzil va Aloqa":
        await update.message.reply_text(
            "📍 **MANZIL:** Samarqand vil., Urgut tumani.\n"
            "📍 **MO'LJAL:** Ilmla o'quv markazi yonida.\n\n"
            "📞 Aloqa: +998 87 848 98 68\n"
            "👨‍💻 Admin: @salokhiddindev\n\n"
            "Bizni tanlaganingiz uchun rahmat! 😊",
            parse_mode="Markdown"
        )

    elif text == "📝 Shikoyat va Takliflar":
        await update.message.reply_text("✍️ Fikringizni yozib qoldiring, biz albatta o'qiymiz!")
        context.user_data['waiting_for'] = 'feedback'

    else:
        # Buyurtmalarni kanalga yo'llash qismi
        wait_state = context.user_data.get('waiting_for')
        
        if wait_state in ['booking', 'food_order', 'feedback']:
            category = {
                'booking': "🖥 KOMPYUTER BAND QILISH",
                'food_order': "🍔 OVQAT BUYURTMASI",
                'feedback': "📝 SHIKOYAT/TAKLIF"
            }.get(wait_state)

            order_msg = (
                f"🔔 **Yangi Xabar:** {category}\n"
                f"━━━━━━━━━━━━━━━\n"
                f"👤 **Mijoz:** {user.first_name}\n"
                f"🆔 **ID:** `{user.id}`\n"
                f"🏷 **Username:** @{user.username}\n"
                f"💬 **Xabar:** {text}\n"
                f"━━━━━━━━━━━━━━━"
            )
            
            # Kanalga yuborish
            await context.bot.send_message(chat_id=ORDER_CHANNEL, text=order_msg, parse_mode="Markdown")
            
            # Mijozga tasdiqlash
            await update.message.reply_text("✅ Rahmat! Xabaringiz qabul qilindi va adminlarga yuborildi. 🚀")
            context.user_data['waiting_for'] = None

def main():
    print("🚀 Bot ishga tushdi...")
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("admin", admin_panel))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_messages))

    app.run_polling()

if __name__ == "__main__":
    main()