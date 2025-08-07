# Telegram Bot with Joining Fee, Tasks, Referrals & Withdraw System

A complete Telegram bot using `python-telegram-bot v20+`, hosted on **Render.com** (Free Tier), storing all data locally in `data.json`.

---

## 🚀 Features

- 💸 **Joining Fee System (100 PKR)**
- ✅ Screenshot verification via admin approval
- 🧾 **Task System** (loaded from JSON)
- 👥 **Referral System** (50 PKR reward)
- 💰 Balance tracking & withdrawals (weekends only)
- 👛 Wallet management (JazzCash, Easypaisa, USDT)
- 🛠️ Admin Panel (user list, broadcast)
- 📦 Data stored locally in JSON

---

## 🛠 Requirements

- Python 3.10+
- Render.com account
- GitHub account

---

## 📁 Files

| File | Purpose |
|------|---------|
| `main.py` | Main bot logic |
| `.env` | Token and config values |
| `data.json` | All user/task/referral data |
| `requirements.txt` | Python dependencies |
| `README.md` | This file |

---

## ⚙️ Setup Instructions

### 1. Clone or Upload to GitHub

Create a new repository and upload these files:

```
.env
main.py
requirements.txt
data.json
README.md
```

---

### 2. Create `.env` File

Make sure your `.env` contains:

```
BOT_TOKEN=your_bot_token_here
WEBHOOK_URL=https://your-render-url.onrender.com/webhook
ADMIN_USERNAME=nomi3242
ADMIN_CHANNEL=@rainouman
JOINING_FEE=100
```

---

### 3. Deploy on Render.com (Free)

- Go to [https://render.com](https://render.com)
- Click **"New Web Service"**
- Connect your GitHub repo
- Use these settings:
  - **Build Command:** `pip install -r requirements.txt`
  - **Start Command:** `python main.py`
  - **Environment:** Python 3.10
- Set Environment Variables if `.env` is not uploaded directly

---

### 4. Webhook Note

Render URL will look like:
```
https://your-bot-name.onrender.com
```

Set webhook inside `main.py` or use this:

```python
await application.bot.set_webhook(f"{WEBHOOK_URL}/webhook")
```

---

### ✅ Admin Commands

| Command | Function |
|---------|----------|
| Reply "Received" | Approve new user |
| `/users` | Show total users |
| `/broadcast <msg>` | Send message to all |

---

### 📬 Contact

Support: [@nomi3242](https://t.me/nomi3242)  
Admin Channel: [@rainouman](https://t.me/rainouman)

---

Enjoy your bot! 🎉