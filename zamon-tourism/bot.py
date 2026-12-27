import os
import threading
import logging
from flask import Flask
import telebot
from telebot import types

logging.basicConfig(level=logging.INFO)
log = logging.getLogger("zamon-tourism")

TOKEN = os.environ["BOT_TOKEN"]
ADMIN_ID = int(os.environ.get("ADMIN_ID", "6338126138"))
PHONE_1 = os.environ.get("PHONE_1", "+998888370273")
PHONE_2 = os.environ.get("PHONE_2", "+998979933700")

bot = telebot.TeleBot(TOKEN, parse_mode="HTML")
app = Flask(__name__)
# Telegram user ID -> {"phone": ..., "name": ..., "lang": ...}
clients = {}

TEXT = {
    "uz": {
        "choose_lang": "Assalomu alaykum! ZAMON TOURISM botiga xush kelibsiz.\nTilni tanlang:",
        "share_phone": "Davom etish uchun telefon raqamingizni tugma orqali yuboring.",
        "phone_button": "📱 Telefon raqamimni yuborish",
        "need_contact": "Iltimos, pastdagi tugma orqali o'zingizning telefon raqamingizni yuboring.",
        "menu": "Asosiy menyu. Kerakli bo'limni tanlang:",
        "umra": "🕋 14 kunlik Umra",
        "turkey": "🇹🇷 Umra + Turkiya",
        "other": "✈️ Boshqa sayohat paketlari",
        "prices": "💰 Narxlar",
        "contact": "📞 Biz bilan bog'lanish",
        "choose_plan": "Siz tanlagan paket: <b>{}</b>\nBuyurtmangiz qabul qilinishi uchun «Buyurtma berish» tugmasini bosing.",
        "order": "✅ Buyurtma berish",
        "sent": "Rahmat! So'rovingiz yuborildi. Tez orada siz bilan bog'lanamiz.\n\nBiz bilan bog'lanish:\n{}\n{}",
        "contact_info": "📞 Biz bilan bog'lanish:\n{}\n{}",
        "other_info": "Boshqa sayohat paketlari bo'yicha ma'lumot olish uchun «Buyurtma berish» tugmasini bosing.",
        "prices_info": "Paket narxlari sana va joylar mavjudligiga qarab belgilanadi. Aniq narxni bilish uchun paketni tanlang yoki biz bilan bog'laning.",
        "admin": "🆕 <b>Yangi mijoz so'rovi — ZAMON TOURISM</b>\n\n👤 Ism: {}\n📱 Telefon: {}\n🧳 Paket: {}\n🌐 Til: O'zbekcha\n🆔 Telegram ID: {}",
    },
    "ru": {
        "choose_lang": "Здравствуйте! Добро пожаловать в ZAMON TOURISM.\nВыберите язык:",
        "share_phone": "Чтобы продолжить, отправьте свой номер телефона кнопкой ниже.",
        "phone_button": "📱 Отправить мой номер",
        "need_contact": "Пожалуйста, отправьте свой номер телефона с помощью кнопки ниже.",
        "menu": "Главное меню. Выберите нужный раздел:",
        "umra": "🕋 Умра на 14 дней",
        "turkey": "🇹🇷 Умра + Турция",
        "other": "✈️ Другие туристические пакеты",
        "prices": "💰 Цены",
        "contact": "📞 Связаться с нами",
        "choose_plan": "Вы выбрали пакет: <b>{}</b>\nНажмите «Оставить заявку», чтобы отправить запрос.",
        "order": "✅ Оставить заявку",
        "sent": "Спасибо! Ваша заявка отправлена. Мы скоро свяжемся с вами.\n\nСвязаться с нами:\n{}\n{}",
        "contact_info": "📞 Связаться с нами:\n{}\n{}",
        "other_info": "Чтобы узнать о других туристических пакетах, нажмите «Оставить заявку».",
        "prices_info": "Стоимость зависит от даты поездки и наличия мест. Выберите пакет или свяжитесь с нами для уточнения цены.",
        "admin": "🆕 <b>Новая заявка — ZAMON TOURISM</b>\n\n👤 Имя: {}\n📱 Телефон: {}\n🧳 Пакет: {}\n🌐 Язык: Русский\n🆔 Telegram ID: {}",
    }
}

def language_keyboard():
    kb = types.InlineKeyboardMarkup()
    kb.row(
        types.InlineKeyboardButton("🇺🇿 O'zbekcha", callback_data="lang_uz"),
        types.InlineKeyboardButton("🇷🇺 Русский", callback_data="lang_ru")
    )
    return kb

def phone_keyboard(lang):
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    kb.add(types.KeyboardButton(TEXT[lang]["phone_button"], request_contact=True))
    return kb

def main_menu(lang):
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.row(TEXT[lang]["umra"], TEXT[lang]["turkey"])
    kb.row(TEXT[lang]["other"], TEXT[lang]["prices"])
    kb.row(TEXT[lang]["contact"])
    return kb

def package_keyboard(lang, package):
    kb = types.InlineKeyboardMarkup()
    kb.add(types.InlineKeyboardButton(TEXT[lang]["order"], callback_data="order_" + package))
    return kb

@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(message.chat.id, TEXT["uz"]["choose_lang"], reply_markup=language_keyboard())

@bot.callback_query_handler(func=lambda c: c.data.startswith("lang_"))
def set_language(call):
    lang = call.data.split("_", 1)[1]
    clients.setdefault(call.from_user.id, {})["lang"] = lang
    bot.answer_callback_query(call.id)
    bot.send_message(call.message.chat.id, TEXT[lang]["share_phone"], reply_markup=phone_keyboard(lang))

@bot.message_handler(content_types=["contact"])
def receive_contact(message):
    contact = message.contact
    lang = clients.get(message.from_user.id, {}).get("lang", "uz")
    if contact.user_id != message.from_user.id:
        bot.send_message(message.chat.id, TEXT[lang]["need_contact"], reply_markup=phone_keyboard(lang))
        return
    phone = contact.phone_number
    if not phone.startswith("+"):
        phone = "+" + phone
    name = (message.from_user.first_name or "") + (" " + message.from_user.last_name if message.from_user.last_name else "")
    clients[message.from_user.id] = {"phone": phone, "name": name.strip(), "lang": lang}
    bot.send_message(message.chat.id, TEXT[lang]["menu"], reply_markup=main_menu(lang))

def require_contact(message):
    lang = clients.get(message.from_user.id, {}).get("lang", "uz")
    if not clients.get(message.from_user.id, {}).get("phone"):
        bot.send_message(message.chat.id, TEXT[lang]["need_contact"], reply_markup=phone_keyboard(lang))
        return False
    return True

@bot.message_handler(func=lambda m: True, content_types=["text"])
def menu_handler(message):
    lang = clients.get(message.from_user.id, {}).get("lang", "uz")
    if message.text in ("🇺🇿 O'zbekcha", "🇷🇺 Русский"):
        bot.send_message(message.chat.id, TEXT["uz"]["choose_lang"], reply_markup=language_keyboard())
        return
    if not require_contact(message):
        return
    t = TEXT[lang]
    mapping = {
        t["umra"]: ("14 kunlik Umra" if lang == "uz" else "Умра на 14 дней", "umra"),
        t["turkey"]: ("Umra + Turkiya" if lang == "uz" else "Умра + Турция", "turkey"),
        t["other"]: (t["other"], "other"),
    }
    if message.text in mapping:
        title, key = mapping[message.text]
        clients[message.from_user.id]["pending_package"] = title
        if key == "other":
            body = t["other_info"]
        else:
            body = t["choose_plan"].format(title)
        bot.send_message(message.chat.id, body, reply_markup=package_keyboard(lang, key))
    elif message.text == t["prices"]:
        bot.send_message(message.chat.id, t["prices_info"], reply_markup=main_menu(lang))
    elif message.text == t["contact"]:
        bot.send_message(message.chat.id, t["contact_info"].format(PHONE_1, PHONE_2), reply_markup=main_menu(lang))
    else:
        bot.send_message(message.chat.id, t["menu"], reply_markup=main_menu(lang))

@bot.callback_query_handler(func=lambda c: c.data.startswith("order_"))
def place_order(call):
    bot.answer_callback_query(call.id)
    user = clients.get(call.from_user.id, {})
    lang = user.get("lang", "uz")
    if not user.get("phone"):
        bot.send_message(call.message.chat.id, TEXT[lang]["need_contact"], reply_markup=phone_keyboard(lang))
        return
    key = call.data.replace("order_", "", 1)
    names = {
        "uz": {"umra": "14 kunlik Umra", "turkey": "Umra + Turkiya", "other": "Boshqa sayohat paketi"},
        "ru": {"umra": "Умра на 14 дней", "turkey": "Умра + Турция", "other": "Другой туристический пакет"}
    }
    package = names[lang].get(key, "—")
    username = "@" + call.from_user.username if call.from_user.username else "username yo'q"
    admin_text = TEXT[lang]["admin"].format(user.get("name", "—"), user["phone"], package, call.from_user.id)
    admin_text += "\n👤 Telegram: " + username
    try:
        bot.send_message(ADMIN_ID, admin_text)
    except Exception:
        log.exception("Could not notify administrator")
        bot.send_message(call.message.chat.id, "Buyurtmani yuborishda xatolik yuz berdi. Iltimos, telefon orqali bog'laning:\n" + PHONE_1 + "\n" + PHONE_2)
        return
    bot.send_message(call.message.chat.id, TEXT[lang]["sent"].format(PHONE_1, PHONE_2), reply_markup=main_menu(lang))

@app.get("/")
def home():
    return "ZAMON TOURISM bot is running", 200

@app.get("/health")
def health():
    return {"status": "ok", "service": "zamon-tourism-bot"}, 200

def run_bot():
    bot.infinity_polling(skip_pending=True, timeout=30, long_polling_timeout=25)

if __name__ == "__main__":
    threading.Thread(target=run_bot, daemon=True).start()
    port = int(os.environ.get("PORT", "10000"))
    app.run(host="0.0.0.0", port=port)
