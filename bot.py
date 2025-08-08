import telebot

TOKEN = "8351077696:AAHr5kiKbVKVOBSIj4wt0C5LRb1Q6be0qrI
"  # сюда вставь токен своего бота
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я твой бот.")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)

if __name__ == "__main__":
    bot.polling(none_stop=True)
