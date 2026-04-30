import asyncio
import requests
import logging
from telegram import Update, ReplyKeyboardMarkup, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
from telegram.request import HTTPXRequest

# Logging setup
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

# --- CONFIGURATION ---
BOT_TOKEN = "8726959373:AAFeN3pVIa1k9Oy_JeBYjO_4U9vS8xjy8A0"
API_URL = "https://anishexploits.site/anish-exploits/api.php?key=demo-testing&num="
DEVELOPER_NAME = "@HKGAMAR_OFFICIAL"
# ---------------------

MAIN_KEYBOARD = ReplyKeyboardMarkup(
    [["🔍 Search Number", "🛡️ About HK GAMER"]],
    resize_keyboard=True
)

def fetch_api(num):
    try:
        # Timeout increased for stability
        r = requests.get(f"{API_URL}{num}", timeout=30)
        return r.json()
    except Exception as e:
        print(f"Error: {e}")
        return None

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    welcome_msg = (
        f"✨ *Welcome to 𝗛𝗞Ꮐᴀᴍᴀʀ 𝙊𝙁𝙁𝙄𝘾𝙄𝘼𝙇Search Bot* ✨\n\n"
        "यह बॉट आपको किसी भी नंबर की जानकारी निकालने में मदद करेगा।"
    )
    await update.message.reply_text(welcome_msg, parse_mode="Markdown", reply_markup=MAIN_KEYBOARD)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()

    if text == "🔍 Search Number":
        await update.message.reply_text("📞 कृपया 10 अंकों का मोबाइल नंबर भेजें:")
        return

    if text == "🛡️ About 𝗛𝗞Ꮐᴀᴍᴀʀ 𝙊𝙁𝙁𝙄𝘾𝙄𝘼𝙇":
        await update.message.reply_text(f"🚀 *Power By: {DEVELOPER_NAME}*\nStay tuned for more scripts!")
        return

    if text.isdigit() and len(text) == 10:
        status_msg = await update.message.reply_text(f"🔎 `{text}` की जानकारी खोजी जा रही है...")
        
        # Async thread for API call
        data = await asyncio.to_thread(fetch_api, text)

        if not data or not data.get("success"):
            await status_msg.edit_text("❌ विवरण नहीं मिला या सर्वर डाउन है।")
            return

        res = data.get("result", [{}])[0]
        
        response_text = (
            f"⚡ *DATA FOUND BY {𝗛𝗞Ꮐᴀᴍᴀʀ 𝙊𝙁𝙁𝙄𝘾𝙄𝘼𝙇}* ⚡\n"
            f"━━━━━━━━━━━━━━━━━━━━━━\n"
            f"👤 *Name:* `{res.get('name', 'N/A')}`\n"
            f"👨‍🦳 *Father:* `{res.get('father_name', 'N/A')}`\n"
            f"📱 *Mobile:* `{res.get('mobile', 'N/A')}`\n"
            f"🆔 *ID No:* `{res.get('id_number', 'N/A')}`\n"
            f"🏠 *Address:* `{res.get('address', 'N/A')}`\n"
            f"📍 *Circle:* `{res.get('circle', 'N/A')}`\n"
            f"━━━━━━━━━━━━━━━━━━━━━━\n"
            f"👑 *Owner:* {𝗛𝗞Ꮐᴀᴍᴀʀ 𝙊𝙁𝙁𝙄𝘾𝙄𝘼𝙇}"
        )
        
        await status_msg.edit_text(response_text, parse_mode="Markdown")
        return

    await update.message.reply_text("⚠️ गलत इनपुट! कृपया सही नंबर दें या मेनू चुनें।")

def main():
    print(f"--- {𝗛𝗞Ꮐᴀᴍᴀʀ 𝙊𝙁𝙁𝙄𝘾𝙄𝘼𝙇} BOT STARTED ---")
    
    request_config = HTTPXRequest(connect_timeout=20, read_timeout=20)
    app = ApplicationBuilder().token(BOT_TOKEN).request(request_config).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    app.run_polling(drop_pending_updates=True)

if __name__ == "__main__":
    main()
