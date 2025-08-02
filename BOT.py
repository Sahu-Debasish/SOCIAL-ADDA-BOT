import telebot
from telebot import types

API_TOKEN = '8310777752:AAGj5ggMbc-ei6PIhvGTbvrjqqodnKovVqE'
bot = telebot.TeleBot(API_TOKEN, parse_mode="HTML")

# Custom WhatsApp message base
WHATSAPP_BASE_URL = "https://wa.me/919040235727?text=I%20want%20"

@bot.message_handler(commands=['start'])
def welcome(message):
    welcome_text = """
✨ <b><i>𝐖𝐄𝐋𝐂𝐎𝐌𝐄 𝐓𝐎 💠 𝗦𝗢𝗖𝗜𝗔𝗟𝗟 𝗔𝗗𝗗𝗔 💠</i></b> ✨

👋 Hello <b>{}</b>! I'm here to assist you.

Click the button below to explore our services 👇
""".format(message.from_user.first_name)

    markup = types.InlineKeyboardMarkup()
    services_btn = types.InlineKeyboardButton("🛍 Services", callback_data="show_services")
    markup.add(services_btn)

    bot.send_message(message.chat.id, welcome_text, reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data == "show_services")
def show_services(call):
    markup = types.InlineKeyboardMarkup(row_width=1)

    services = [
        ("📺 YouTube", "YouTube"),
        ("📷 Instagram", "Instagram"),
        ("📘 Facebook", "Facebook"),
        ("🐦 Twitter", "Twitter"),
        ("📨 Telegram", "Telegram"),
        ("🎧 Spotify", "Spotify"),
        ("🎵 TikTok", "TikTok")
    ]

    for text, service in services:
        wa_url = WHATSAPP_BASE_URL + service + "%20service"
        btn = types.InlineKeyboardButton(text, url=wa_url)
        markup.add(btn)

    bot.edit_message_text(chat_id=call.message.chat.id,
                          message_id=call.message.message_id,
                          text="🛍 <b>Select a Service Below:</b>",
                          reply_markup=markup,
                          parse_mode="HTML")

print("✅ Bot with WhatsApp service links is running...")
bot.polling()
