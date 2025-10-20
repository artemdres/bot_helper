import telebot
import json
import requests

tokin = "7366659022:AAHDGcApTqqZtUh1evAarOVr_c4ZNZOMW5Q"

requests.get(f"https://api.telegram.org/bot{tokin}/deleteWebhook")





bot=telebot.TeleBot(tokin)
slovar_zalobov={}




@bot.message_handler(["sizes"])
def obrabocik_sizes(message):
    bot.send_message(message.chat.id, "XS: 88 см (обхват груди), 68 см (длина)"+"\n"+"S: 94 см (обхват груди), 70 см (длина)"+"\n"+"M: 100 см (обхват груди), 72 см (длина)"+"\n"+"L: 106 см (обхват груди), 74 см (длина)"+"\n"+"XL: 112 см (обхват груди), 76 см (длина)"+"\n"+"XXL: 118 см (обхват груди), 78 см (длина)")
    
    
@bot.message_handler(["services"])    
def obrabocik_services(message):
    bot.send_message(message.chat.id, "Стандартная печать: Печать на футболках методом шелкографии. Идеально подходит для больших тиражей."+"\n"+"\n"+"\n"+"Цифровая печать: Позволяет печатать изображения высокого качества прямо на футболку. Отлично подходит для фотографий и детализированных изображений."+"\n"+"\n"+"\n"+"Термотрансферная печать: Используется для печати на футболках из синтетических материалов. Идеальный вариант для спортивной формы."+"\n"+"\n"+"\n"+"Прямая печать на ткани (DTG): Позволяет печатать непосредственно на футболке без предварительной подготовки. Отличается высокой стойкостью и качеством изображения."+"\n"+"\n"+"\n"+"Вышивка: Добавьте ваш логотип или дизайн на футболку с помощью вышивки для дополнительного шарма и изысканности.")   
    
    
@bot.message_handler(["questions"])    
def obrabocik_questions(message):
    bot.send_message(message.chat.id, "Вопросы:"+"\n"+"Как сделать заказ на печать футболки?"+"\n"+"\n"+"Можно ли заказать печать с собственным дизайном?"+"\n"+"\n"+"Сколько времени занимает выполнение заказа?"+"\n"+"\n"+"Какие способы оплаты доступны?"+"\n"+"\n"+"Есть ли возможность возврата, если товар не подошёл?"+"\n"+"какой хотите задать вопрос?")        
    bot.register_next_step_handler_by_chat_id(message.chat.id, otveti_na_voprossi )


def zalaba(message):
    bot.send_message(message.chat.id, "спасибо")
    fail=open("otzev.json", "r", encoding="UTF-8")
    slovar=json.load(fail)
    if str(message.chat.id) in slovar:
        slovar[str(message.chat.id)].append(message.text)
    else:
        slovar[str(message.chat.id)]=[message.text]
    fail.close()
    fail=open("otzev.json", "w", encoding="UTF-8")
    json.dump(slovar, fail, ensure_ascii=False, indent=4)
    fail.close()
    
@bot.message_handler(["complaint"])
def obrabocik_complaint(message):
    bot.send_message(message.chat.id, "напишите вашу жалабу")    
    bot.register_next_step_handler_by_chat_id(message.chat.id, zalaba )
    
    
    
    
def otveti_na_voprossi(message):
    if message.text=="Как сделать заказ на печать футболки?":  
        bot.send_message(message.chat.id, "Ответ: Чтобы сделать заказ, выберите услугу в разделе /services, определите подходящий размер в разделе /sizes и отправьте нам дизайн по почте example@gmail.com. Мы свяжемся с вами для подтверждения заказа.")
    elif message.text=="Можно ли заказать печать с собственным дизайном?":
        bot.send_message(message.chat.id, "Ответ: Да, вы можете заказать печать с любым дизайном. Пожалуйста, убедитесь, что ваш дизайн соответствует нашим требованиям к качеству.")
    elif message.text=="Сколько времени занимает выполнение заказа?":
        bot.send_message(message.chat.id, "Ответ: Стандартное время выполнения заказа — от 3 до 5 рабочих дней. Сроки могут варьироваться в зависимости от сложности и объёма заказа.")
    elif message.text=="Какие способы оплаты доступны?":
        bot.send_message(message.chat.id, "Ответ: Мы принимаем банковские карты, электронные переводы и наличные при получении.")
    elif message.text=="Есть ли возможность возврата, если товар не подошёл?":
        bot.send_message(message.chat.id, "Ответ: Да, в случае производственного брака или если финальный продукт значительно отличается от вашего дизайна, вы можете вернуть товар в течение 14 дней после получения.")
    
    
    
    
bot.polling()