import os
import threading
from flask import Flask
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# Load environment variables
BOT_TOKEN = os.getenv("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")
ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "SB24_Support")  # Without @
WEB_LINK = os.getenv("WEB_LINK", "https://t.me/SB24_Support")

bot = telebot.TeleBot(BOT_TOKEN, parse_mode="HTML")
app = Flask(__name__)


# --- Keep-Alive Web Server for Railway ---
@app.route("/")
def health_check():
    return "SB24 Bot is running 24/7!", 200


def run_web():
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)


# --- Keyboards ---
def main_menu_keyboard():
    markup = InlineKeyboardMarkup(row_width=2)
    markup.add(
        InlineKeyboardButton("🎰 ហ្គេមកំសាន្ត", callback_data="menu_games"),
        InlineKeyboardButton("🎁 ប្រូម៉ូសិន", callback_data="menu_promo"),
        InlineKeyboardButton("📖 របៀបលេង", callback_data="menu_guide"),
        InlineKeyboardButton("💬 ទំនាក់ទំនង 24h", url=f"https://t.me/{ADMIN_USERNAME}"),
    )
    markup.add(
        InlineKeyboardButton("🚀 ចូលលេងឥឡូវនេះ", url=WEB_LINK)
    )
    return markup


def back_keyboard():
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("🔙 ត្រឡប់ទៅម៉ឺនុយដើម", callback_data="menu_home"))
    return markup


# --- Command Handlers ---
@bot.message_handler(commands=["start"])
def handle_start(message):
    user_name = message.from_user.first_name or "សមាជិក"
    text = (
        f"🏆 <b>សូមស្វាគមន៍ {user_name} មកកាន់ SB24!</b>\n\n"
        "✨ ពិភពហ្គេមកំសាន្តឈានមុខគេ សេវាកម្ម 24h ទំនុកចិត្ត និងសុវត្ថិភាព 100% ✅\n\n"
        "👇 សូមជ្រើសរើសម៉ឺនុយខាងក្រោម៖"
    )
    bot.send_message(message.chat.id, text, reply_markup=main_menu_keyboard())


@bot.message_handler(commands=["games"])
def handle_games(message):
    text = (
        "🎰 <b>ប្រភេទហ្គេមកំសាន្តនៅ SB24</b>\n\n"
        "• 🃏 <b>បៀរបាការ៉ាត (Live Casino)</b> - ផ្សាយផ្ទាល់ច្បាស់ត្រជាក់ភ្នែក\n"
        "• 🎰 <b>ស្លតហ្គេម (Slots)</b> - ងាយស្រួលលេង រង្វាន់ធំៗ\n"
        "• ⚽ <b>កីឡា (Sports)</b> - គ្រប់គូប្រកួតធំៗទូទាំងពិភពលោក\n"
        "• 🐟 <b>បាញ់ត្រី (Fishing)</b> - រូបភាព 3D រស់រវើក\n\n"
        "⚡ ប្រព័ន្ធស្វ័យប្រវត្តិ 24 ម៉ោង!"
    )
    bot.send_message(message.chat.id, text, reply_markup=back_keyboard())


@bot.message_handler(commands=["promo"])
def handle_promo(message):
    text = (
        "🎁 <b>ប្រូម៉ូសិនពិសេសប្រចាំថ្ងៃ SB24</b>\n\n"
        "✅ ស្វាគមន៍សមាជិកថ្មី ទទួលបានប្រាក់បន្ថែមភ្លាមៗ\n"
        "✅ បង្វិលសងប្រាក់ចាញ់ប្រចាំសប្តាហ៍\n"
        "✅ ណែនាំមិត្តភក្តិ ទទួលបានប្រាក់រង្វាន់បន្ថែម\n\n"
        "💬 សាកសួរព័ត៌មានលម្អិតជាមួយក្រុមការងារ 24/7!"
    )
    bot.send_message(message.chat.id, text, reply_markup=back_keyboard())


@bot.message_handler(commands=["support", "help"])
def handle_support(message):
    text = (
        "💬 <b>ផ្នែកបម្រើសេវាកម្មអតិថិជន SB24 (24/7)</b>\n\n"
        "ក្រុមការងារយើងខ្ញុំរង់ចាំបម្រើ និងដោះស្រាយរាល់ចម្ងល់របស់លោកអ្នក 24 ម៉ោងពេញ។\n\n"
        f"👉 ទំនាក់ទំនងផ្ទាល់៖ @{ADMIN_USERNAME}"
    )
    bot.send_message(message.chat.id, text, reply_markup=back_keyboard())


# --- Callback Query Handlers ---
@bot.callback_query_handler(func=lambda call: True)
def handle_callbacks(call):
    bot.answer_callback_query(call.id)
    if call.data == "menu_home":
        text = (
            "🏆 <b>ម៉ឺនុយដើម SB24</b>\n\n"
            "សេវាកម្ម 24h ទំនុកចិត្ត និងសុវត្ថិភាព 100% ✅\n"
            "👇 សូមជ្រើសរើសម៉ឺនុយខាងក្រោម៖"
        )
        bot.edit_message_text(
            text, call.message.chat.id, call.message.message_id, reply_markup=main_menu_keyboard()
        )
    elif call.data == "menu_games":
        text = (
            "🎰 <b>ប្រភេទហ្គេមកំសាន្តនៅ SB24</b>\n\n"
            "• 🃏 បៀរបាការ៉ាត (Live Casino)\n"
            "• 🎰 ស្លតហ្គេម (Slots)\n"
            "• ⚽ កីឡា (Sports)\n"
            "• 🐟 បាញ់ត្រី (Fishing)\n\n"
            "⚡ ដំណើរការរហ័ស 24 ម៉ោង!"
        )
        bot.edit_message_text(
            text, call.message.chat.id, call.message.message_id, reply_markup=back_keyboard()
        )
    elif call.data == "menu_promo":
        text = (
            "🎁 <b>ប្រូម៉ូសិនពិសេស SB24</b>\n\n"
            "✅ ប្រាក់បន្ថែមសម្រាប់សមាជិកថ្មី\n"
            "✅ ប្រាក់បង្វិលសងប្រចាំសប្តាហ៍\n"
            "✅ រង្វាន់ណែនាំមិត្តភក្តិ"
        )
        bot.edit_message_text(
            text, call.message.chat.id, call.message.message_id, reply_markup=back_keyboard()
        )
    elif call.data == "menu_guide":
        text = (
            "📖 <b>របៀបចាប់ផ្តើមលេងជាមួយ SB24</b>\n\n"
            "1️⃣ ចុចប៊ូតុង <b>ទំនាក់ទំនង 24h</b> ឬ <b>ចូលលេងឥឡូវនេះ</b>\n"
            "2️⃣ ចុះឈ្មោះបង្កើតគណនីដោយឥតគិតថ្លៃ\n"
            "3️⃣ ជ្រើសរើសហ្គេមដែលអ្នកពេញចិត្ត និងរីករាយកម្សាន្ត!"
        )
        bot.edit_message_text(
            text, call.message.chat.id, call.message.message_id, reply_markup=back_keyboard()
        )


# --- Fallback for any plain text message ---
@bot.message_handler(func=lambda message: True)
def handle_fallback(message):
    bot.send_message(
        message.chat.id,
        "👋 សូមចុចជ្រើសរើសម៉ឺនុយខាងក្រោម ឬវាយពាក្យ /start ដើម្បីចាប់ផ្តើម៖",
        reply_markup=main_menu_keyboard(),
    )


if __name__ == "__main__":
    # Start Flask server in background thread
    threading.Thread(target=run_web, daemon=True).start()
    print("SB24 Bot is running...")
    bot.infinity_polling(skip_pending=True)
