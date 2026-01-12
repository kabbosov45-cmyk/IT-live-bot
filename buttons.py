from aiogram.types import ReplyKeyboardMarkup,KeyboardButton


btn=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="💻IT LIVE o'quv markazi haqida"),KeyboardButton(text="📚Kurslar")],
    [KeyboardButton(text="👤Mentorlar"),KeyboardButton(text="📞Biz bilan bog'lanish",request_contact=True)],
    [KeyboardButton(text="📍Lokatsiyamiz")]
],resize_keyboard=True)


kurslar=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="🤖Robotexnika"),KeyboardButton(text="📂Foundation")],
    [KeyboardButton(text="📊Frontend"),KeyboardButton(text="🔍Backend")],
    [KeyboardButton(text="🧾Buxgalteriya")],
    [KeyboardButton(text="🔙Orqaga")]
],resize_keyboard=True)


mentorlar=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="🙂Haydarov Jasur"),KeyboardButton(text="🫡Qambarov Vohidjon")],
    [KeyboardButton(text="😗Farxodov Islom"),KeyboardButton(text="😎Isroilov Ravshan")],
    [KeyboardButton(text="🤩Anorboyev Asilbek")],
    [KeyboardButton(text="🔙Orqaga")]
],resize_keyboard=True)

admin_kb=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="💬Hammaga sms yuborish"),KeyboardButton(text="🖼Hammaga rasm yuborish yuborish")],
    [KeyboardButton(text="📷Hammaga video yuborish "),KeyboardButton(text="🎶Hammaga audio yuborish ")],
    [KeyboardButton(text="🔙Orqaga")]
],resize_keyboard=True)