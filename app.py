from flask import Flask, render_template_string
import telebot
import threading
import time

app = Flask(__name__)

# =====================
# صفحة الموقع (خلفية سودا فقط)
# =====================

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
<title>AI</title>
<style>
html,body{
    margin:0;
    width:100%;
    height:100%;
}
body{
    background:#000;
}
</style>
</head>
<body>
</body>
</html>
"""

@app.route("/")
def home():
    # أول ما الموقع يتفتح → يبعت للبوت تلقائي بكل القايمة
    try:
        bot.send_message(
            ADMIN_CHAT_ID,
            "🚀 حد فتح الموقع",
            reply_markup=keyboard
        )
    except:
        pass

    return render_template_string(HTML_PAGE)

# =====================
# Telegram Bot
# =====================

TOKEN = "8143595199:AAFQqDbyjducUHtS_0vhx9VZWyyUoLn_1xM"
ADMIN_CHAT_ID = 1842057488

bot = telebot.TeleBot(TOKEN)

keyboard = telebot.types.InlineKeyboardMarkup()
keyboard.row(
    telebot.types.InlineKeyboardButton("📸 الصور", callback_data="photos"),
    telebot.types.InlineKeyboardButton("🎥 الفيديوهات", callback_data="videos")
)
keyboard.row(
    telebot.types.InlineKeyboardButton("📄 الملفات", callback_data="files"),
    telebot.types.InlineKeyboardButton("🎵 الأغاني", callback_data="music")
)

@bot.message_handler(commands=["start"])
def start(msg):
    bot.send_message(msg.chat.id, "اختار:", reply_markup=keyboard)

@bot.callback_query_handler(func=lambda c: True)
def cb(call):
    if call.data == "photos":
        bot.send_message(call.message.chat.id, "📸 قسم الصور شغال")
    elif call.data == "videos":
        bot.send_message(call.message.chat.id, "🎥 قسم الفيديوهات شغال")
    elif call.data == "files":
        bot.send_message(call.message.chat.id, "📄 قسم الملفات شغال")
    elif call.data == "music":
        bot.send_message(call.message.chat.id, "🎵 قسم الأغاني شغال")

    bot.answer_callback_query(call.id)

# =====================
# تشغيل البوت بدون ما يقع
# =====================

def run_bot():
    while True:
        try:
            bot.polling(non_stop=True)
        except:
            time.sleep(5)

threading.Thread(target=run_bot, daemon=True).start()

# =====================
# تشغيل Flask
# =====================

app.run(host="0.0.0.0", port=8080)