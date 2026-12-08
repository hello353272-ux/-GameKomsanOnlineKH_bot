import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

# Enable logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

# Environment Variables (Set these in Railway Variables)
BOT_TOKEN = os.getenv("BOT_TOKEN")
WEBSITE_URL = os.getenv("WEBSITE_URL", "https://example.com")
SUPPORT_URL = os.getenv("SUPPORT_URL", "https://t.me/YourSupportUsername")
CHANNEL_URL = os.getenv("CHANNEL_URL", "https://t.me/YourChannelUsername")


def main_menu_keyboard() -> InlineKeyboardMarkup:
    keyboard = [
        [
            InlineKeyboardButton("🌐 ចូលទៅកាន់វេបសាយ (Play Now)", url=WEBSITE_URL),
        ],
        [
            InlineKeyboardButton("🎰 ប្រភេទហ្គេម (Games)", callback_data="games"),
            InlineKeyboardButton("🎁 ប្រូម៉ូសិន (Promos)", callback_data="promo"),
        ],
        [
            InlineKeyboardButton("📢 ឆានែលផ្លូវការ (Channel)", url=CHANNEL_URL),
            InlineKeyboardButton("👨‍💻 ផ្នែកបម្រើសេវា 24/7", url=SUPPORT_URL),
        ],
        [
            InlineKeyboardButton("⚖️ គោលការណ៍ 18+ (Terms)", callback_data="rules"),
        ],
    ]
    return InlineKeyboardMarkup(keyboard)


def back_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [[InlineKeyboardButton("🔙 ត្រឡប់ទៅម៉ឺនុយដើម (Main Menu)", callback_data="back_main")]]
    )


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    welcome_text = (
        "🎮 <b>សូមស្វាគមន៍មកកាន់ ពិភពហ្គេមកំសាន្ត Casino Online!</b>\n\n"
        "🔔 វេបសាយកម្សាន្តដែលមានទំនុកចិត្តខ្ពស់បំផុតនៅកម្ពុជា ✅\n\n"
        "✨ <b>សេវាកម្មរបស់យើង៖</b>\n"
        "• ហ្គេមស្លត និងហ្គេមបាញ់ត្រីសម្បូរបែប\n"
        "• កាស៊ីណូផ្សាយផ្ទាល់ និងកីឡា\n"
        "• ប្រព័ន្ធប្រតិបត្តិការរហ័សទាន់ចិត្ត ២៤/៧\n\n"
        "⚠️ <i>បញ្ជាក់៖ សម្រាប់តែអ្នកមានអាយុ ១៨ឆ្នាំឡើងទៅប៉ុណ្ណោះ (18+ Only)។</i>\n\n"
        "👇 សូមជ្រើសរើសម៉ឺនុយខាងក្រោម៖"
    )
    await update.message.reply_text(
        welcome_text,
        parse_mode="HTML",
        reply_markup=main_menu_keyboard(),
    )


async def games_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = (
        "🎰 <b>បញ្ជីហ្គេមកំសាន្តពេញនិយម៖</b>\n\n"
        "1️⃣ <b>Live Casino:</b> បាការ៉ាត់ រ៉ូឡែត ខ្លាឃ្លោក\n"
        "2️⃣ <b>Slot Games:</b> ហ្គេមស្លតទំនើបៗជាច្រើនប្រភេទ\n"
        "3️⃣ <b>Fishing Games:</b> ហ្គេមបាញ់ត្រីក្រាហ្វិកច្បាស់ត្រជាក់ភ្នែក\n"
        "4️⃣ <b>Sports:</b> ការប្រកួតកីឡាជាតិ និងអន្តរជាតិ\n\n"
        "👉 ចុចប៊ូតុងខាងក្រោមដើម្បីចូលលេងកម្សាន្ត!"
    )
    keyboard = InlineKeyboardMarkup(
        [
            [InlineKeyboardButton("🌐 ចូលលេងឥឡូវនេះ", url=WEBSITE_URL)],
            [InlineKeyboardButton("🔙 ត្រឡប់ក្រោយ", callback_data="back_main")],
        ]
    )
    await update.message.reply_text(text, parse_mode="HTML", reply_markup=keyboard)


async def promo_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = (
        "🎁 <b>ព័ត៌មានប្រូម៉ូសិនពិសេសប្រចាំថ្ងៃ៖</b>\n\n"
        "🌟 ស្វាគមន៍សមាជិកថ្មីជាមួយការផ្តល់ជូនពិសេស\n"
        "🌟 ប្រាក់បន្ថែមប្រចាំថ្ងៃសម្រាប់សមាជិកសកម្ម\n"
        "🌟 តាមដានឆានែលផ្លូវការដើម្បីទទួលបានព័ត៌មានថ្មីៗ\n\n"
        "📲 សូមទាក់ទងក្រុមការងារ 24/7 សម្រាប់ព័ត៌មានលម្អិត។"
    )
    keyboard = InlineKeyboardMarkup(
        [
            [InlineKeyboardButton("👨‍💻 សាកសួរព័ត៌មាន 24/7", url=SUPPORT_URL)],
            [InlineKeyboardButton("🔙 ត្រឡប់ក្រោយ", callback_data="back_main")],
        ]
    )
    await update.message.reply_text(text, parse_mode="HTML", reply_markup=keyboard)


async def support_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = (
        "👨‍💻 <b>ផ្នែកបម្រើសេវាកម្មអតិថិជន ២៤/៧</b>\n\n"
        "ក្រុមការងារយើងខ្ញុំរង់ចាំបម្រើ និងដោះស្រាយរាល់ចម្ងល់របស់លោកអ្នកគ្រប់ពេលវេលា។\n\n"
        "👇 ចុចប៊ូតុងខាងក្រោមដើម្បីជជែកផ្ទាល់៖"
    )
    keyboard = InlineKeyboardMarkup(
        [
            [InlineKeyboardButton("💬 ទំនាក់ទំនង Admin 24/7", url=SUPPORT_URL)],
            [InlineKeyboardButton("🔙 ត្រឡប់ក្រោយ", callback_data="back_main")],
        ]
    )
    await update.message.reply_text(text, parse_mode="HTML", reply_markup=keyboard)


async def rules_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = (
        "⚖️ <b>គោលការណ៍ និងលក្ខខណ្ឌប្រើប្រាស់ (18+ Only)</b>\n\n"
        "1. សេវាកម្មនេះសម្រាប់តែអ្នកប្រើប្រាស់ដែលមានអាយុចាប់ពី <b>១៨ឆ្នាំឡើងទៅ</b> ប៉ុណ្ណោះ។\n"
        "2. ការកម្សាន្តគឺជាការសម្រេចចិត្តផ្ទាល់ខ្លួន សូមលេងដោយការទទួលខុសត្រូវ។\n"
        "3. រក្សាសិទ្ធិគ្រប់យ៉ាងដោយ ពិភពហ្គេមកំសាន្ត Casino Online។"
    )
    await update.message.reply_text(text, parse_mode="HTML", reply_markup=back_keyboard())


async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()

    if query.data == "games":
        text = (
            "🎰 <b>បញ្ជីហ្គេមកំសាន្តពេញនិយម៖</b>\n\n"
            "1️⃣ <b>Live Casino:</b> បាការ៉ាត់ រ៉ូឡែត ខ្លាឃ្លោក\n"
            "2️⃣ <b>Slot Games:</b> ហ្គេមស្លតទំនើបៗជាច្រើនប្រភេទ\n"
            "3️⃣ <b>Fishing Games:</b> ហ្គេមបាញ់ត្រីក្រាហ្វិកច្បាស់\n"
            "4️⃣ <b>Sports:</b> ការប្រកួតកីឡាជាតិ និងអន្តរជាតិ"
        )
        kb = InlineKeyboardMarkup(
            [
                [InlineKeyboardButton("🌐 ចូលលេងឥឡូវនេះ", url=WEBSITE_URL)],
                [InlineKeyboardButton("🔙 ត្រឡប់ក្រោយ", callback_data="back_main")],
            ]
        )
        await query.edit_message_text(text, parse_mode="HTML", reply_markup=kb)

    elif query.data == "promo":
        text = (
            "🎁 <b>ព័ត៌មានប្រូម៉ូសិនពិសេសប្រចាំថ្ងៃ៖</b>\n\n"
            "🌟 ស្វាគមន៍សមាជិកថ្មីជាមួយការផ្តល់ជូនពិសេស\n"
            "🌟 ប្រាក់បន្ថែមប្រចាំថ្ងៃសម្រាប់សមាជិកសកម្ម\n\n"
            "📲 សូមទាក់ទងក្រុមការងារ 24/7 សម្រាប់ព័ត៌មានលម្អិត។"
        )
        kb = InlineKeyboardMarkup(
            [
                [InlineKeyboardButton("👨‍💻 សាកសួរព័ត៌មាន 24/7", url=SUPPORT_URL)],
                [InlineKeyboardButton("🔙 ត្រឡប់ក្រោយ", callback_data="back_main")],
            ]
        )
        await query.edit_message_text(text, parse_mode="HTML", reply_markup=kb)

    elif query.data == "rules":
        text = (
            "⚖️ <b>គោលការណ៍ និងលក្ខខណ្ឌប្រើប្រាស់ (18+ Only)</b>\n\n"
            "1. សម្រាប់តែអ្នកមានអាយុចាប់ពី <b>១៨ឆ្នាំឡើងទៅ</b> ប៉ុណ្ណោះ។\n"
            "2. សូមលេងកម្សាន្តដោយការទទួលខុសត្រូវ។"
        )
        await query.edit_message_text(text, parse_mode="HTML", reply_markup=back_keyboard())

    elif query.data == "back_main":
        welcome_text = (
            "🎮 <b>សូមស្វាគមន៍មកកាន់ ពិភពហ្គេមកំសាន្ត Casino Online!</b>\n\n"
            "🔔 វេបសាយកម្សាន្តដែលមានទំនុកចិត្តខ្ពស់បំផុតនៅកម្ពុជា ✅\n\n"
            "⚠️ <i>សម្រាប់តែអ្នកមានអាយុ ១៨ឆ្នាំឡើងទៅប៉ុណ្ណោះ (18+ Only)។</i>\n\n"
            "👇 សូមជ្រើសរើសម៉ឺនុយខាងក្រោម៖"
        )
        await query.edit_message_text(
            welcome_text, parse_mode="HTML", reply_markup=main_menu_keyboard()
        )


def main() -> None:
    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN environment variable is missing!")

    application = Application.builder().token(BOT_TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("games", games_command))
    application.add_handler(CommandHandler("promo", promo_command))
    application.add_handler(CommandHandler("support", support_command))
    application.add_handler(CommandHandler("rules", rules_command))
    application.add_handler(CallbackQueryHandler(button_handler))

    logger.info("Bot is starting...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
