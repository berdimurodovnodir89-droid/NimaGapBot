from telegram import Update, ReplyKeyboardMarkup, KeyboardButton, WebAppInfo
from telegram.ext import CallbackContext


def get_main_menu():
    buttons = [
        [KeyboardButton("🛍 Buyurtma berish", web_app=WebAppInfo(url="https://google.com"))],
        [KeyboardButton("📦 Buyurtmalarim"), KeyboardButton("⚙️ Sozlamalar")],
        [KeyboardButton("ℹ️ Biz haqimizda"), KeyboardButton("✍️ Fikr qoldirish")]
    ]
    return ReplyKeyboardMarkup(buttons, resize_keyboard=True)

def get_settings_menu():
    buttons = [
        [KeyboardButton("🌐 Tilni o'zgartirish")],
        [KeyboardButton("📞 Telefon raqamingizni o'zgartiring")],
        [KeyboardButton("⬅️ Orqaga")]
    ]
    return ReplyKeyboardMarkup(buttons, resize_keyboard=True)

def get_lang_menu():
    buttons = [[KeyboardButton("🇺🇿 O'zbekcha")], [KeyboardButton("🇷🇺 Русский")], [KeyboardButton("⬅️ Orqaga")]]
    return ReplyKeyboardMarkup(buttons, resize_keyboard=True)

def get_phone_menu():
    buttons = [[KeyboardButton("📱 Mening raqamim", request_contact=True)], [KeyboardButton("⬅️ Orqaga")]]
    return ReplyKeyboardMarkup(buttons, resize_keyboard=True)

def start_command(update: Update, context: CallbackContext):
    update.message.reply_text(
        f"Salom {update.effective_user.first_name}! @NmaGapSuhbat_bot ga xush kelibsiz.",
        reply_markup=get_main_menu()
    )

def echo_message(update: Update, context: CallbackContext):
    text = update.message.text

    if text == "⚙️ Sozlamalar":
        update.message.reply_text("Sozlamalar bo'limi:", reply_markup=get_settings_menu())
    
    elif text == "🌐 Tilni o'zgartirish":
        update.message.reply_text("Iltimos, tilni tanlang:", reply_markup=get_lang_menu())
    
    elif text == "📞 Telefon raqamingizni o'zgartiring":
        update.message.reply_text("Tugmani bosib telefon raqamingizni yuboring:", reply_markup=get_phone_menu())
    
    elif text == "ℹ️ Biz haqimizda":
        about_text = (
            "📍 Manzil: Toshkent sh., Chilonzor tumani\n"
            "📞 Tel: +998 90 123 45 67\n"
            "🕒 Ish vaqti: 09:00 - 22:00\n"
            "🚚 Yetkazib berish xizmati mavjud!"
        )
        update.message.reply_text(about_text, reply_markup=get_main_menu())
    
    elif text == "✍️ Fikr qoldirish":
        fikr_text = (
            "Biz sizning fikringizni qadrlaymiz! Buyurtmadan so'ng shu yerda fikr qoldiring.\n\n"
            "Fikr qoldirish uchun xabar yozib yuboring."
        )
        update.message.reply_text(fikr_text, reply_markup=ReplyKeyboardMarkup([[KeyboardButton("⬅️ Orqaga")]], resize_keyboard=True))
    
    elif text == "⬅️ Orqaga":
        update.message.reply_text("Asosiy menyu:", reply_markup=get_main_menu())
    
    elif text in ["🇺🇿 O'zbekcha", "🇷🇺 Русский"]:
        update.message.reply_text(f"Til {text}ga o'zgartirildi!", reply_markup=get_main_menu())
    
    elif text == "📦 Buyurtmalarim":
        update.message.reply_text("Sizda hozircha faol buyurtmalar yo'q.", reply_markup=get_main_menu())
    
    else:
      
        update.message.reply_text(f"Siz yozdingiz: {text}")

def contact_handler(update: Update, context: CallbackContext):
    phone = update.effective_message.contact.phone_number
    update.message.reply_text(f"Raqamingiz qabul qilindi: {phone}", reply_markup=get_main_menu())



from telegram.ext import Updater, CommandHandler, MessageHandler, Filters
from bot.config.config import BOT_TOKEN
from bot.handlers import start_command, echo_message, contact_handler

def main():
    if not BOT_TOKEN:
        print("XATO: BOT_TOKEN topilmadi! .env faylini tekshiring.")
        return

    updater = Updater(BOT_TOKEN, use_context=True)
    dp = updater.dispatcher

 
    dp.add_handler(CommandHandler("start", start_command))
    dp.add_handler(MessageHandler(Filters.contact, contact_handler))
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, echo_message))

    print("Bot muvaffaqiyatli ishga tushdi...")
    updater.start_polling()
    updater.idle()

if __name__ == '__main__':
    main()