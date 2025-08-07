import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackContext, MessageHandler, filters, CallbackQueryHandler
import json
import os
from datetime import datetime

# Load environment variables
from dotenv import load_dotenv
load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
CHANNEL = "@rainouman"
ADMIN_USERNAME = "@nomi3242"
JOINING_FEE = 100

# Setup logging
logging.basicConfig(format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO)
logger = logging.getLogger(__name__)

# Load data
DATA_FILE = "data.json"
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w") as f:
        json.dump({}, f)

def load_data():
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

# Start command
async def start(update: Update, context: CallbackContext):
    user = update.effective_user
    data = load_data()
    if str(user.id) not in data:
        data[str(user.id)] = {
            "balance": 0,
            "wallet": "",
            "referred_by": None,
            "has_paid": False
        }
        save_data(data)

    keyboard = [[InlineKeyboardButton("Join Channel", url=f"https://t.me/{CHANNEL[1:]}")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        f"👋 Welcome {user.first_name}!

To continue, please join our channel and pay the joining fee of PKR {JOINING_FEE}.",
        reply_markup=reply_markup
    )

# Verify screenshot
async def verify(update: Update, context: CallbackContext):
    user = update.effective_user
    if update.message.photo:
        await update.message.reply_text("✅ Screenshot received. Please wait for admin approval.")
        await context.bot.send_photo(chat_id=ADMIN_USERNAME, photo=update.message.photo[-1].file_id, caption=f"Verification from {user.mention_html()}", parse_mode="HTML")
    else:
        await update.message.reply_text("❌ Please send a valid screenshot.")

# Referral system
async def referral(update: Update, context: CallbackContext):
    user = update.effective_user
    data = load_data()
    code = str(user.id)
    await update.message.reply_text(f"🔗 Your referral link:
https://t.me/{context.bot.username}?start={code}")

# Withdraw (weekends only)
async def withdraw(update: Update, context: CallbackContext):
    today = datetime.now().weekday()
    if today not in [5, 6]:  # Saturday or Sunday
        await update.message.reply_text("❌ Withdrawals are only allowed on weekends (Saturday & Sunday).")
        return
    user = update.effective_user
    data = load_data()
    user_data = data.get(str(user.id), {})
    if user_data.get("balance", 0) < 100:
        await update.message.reply_text("❌ Minimum 100 PKR required to withdraw.")
        return
    await update.message.reply_text("💸 Your withdraw request has been sent to admin.")
    await context.bot.send_message(chat_id=ADMIN_USERNAME, text=f"Withdraw request from {user.username} — Balance: {user_data['balance']}")

# Set wallet
async def set_wallet(update: Update, context: CallbackContext):
    user = update.effective_user
    data = load_data()
    wallet = " ".join(context.args)
    if not wallet:
        await update.message.reply_text("❌ Please enter your wallet address like this:
/setwallet your_wallet")
        return
    data[str(user.id)]["wallet"] = wallet
    save_data(data)
    await update.message.reply_text(f"✅ Wallet set to: {wallet}")

# Balance check
async def balance(update: Update, context: CallbackContext):
    user = update.effective_user
    data = load_data()
    bal = data.get(str(user.id), {}).get("balance", 0)
    await update.message.reply_text(f"💰 Your current balance: PKR {bal}")

def main():
    application = Application.builder().token(TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("verify", verify))
    application.add_handler(CommandHandler("referral", referral))
    application.add_handler(CommandHandler("withdraw", withdraw))
    application.add_handler(CommandHandler("setwallet", set_wallet))
    application.add_handler(CommandHandler("balance", balance))
    application.add_handler(MessageHandler(filters.PHOTO, verify))

    application.run_polling()

if __name__ == "__main__":
    main()
