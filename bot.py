import telebot
import time
from parserCB import titlee   

token = "8569107662:AAEH491rsm68KX9MGXdcczSv6G9VBCdpcqs"
bot = telebot.TeleBot(token)

@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(message.chat.id, "Привет! Что бы проверить кейсы введите /case")
@bot.message_handler(commands=["case"])
def case(message):
    all_case = titlee()
    for case in all_case:
        bot.send_message(
            message.chat.id,
            f'Кейс: {case["title"]}\n{case["status"]}\nЦена: {case["price"]}\nСсылка на кейc: {case["link"]}'
        ) #отправляет данные через комманду
        time.sleep(0.1) #задержка что бы не произошло ошибки
print("Работает")
bot.polling()