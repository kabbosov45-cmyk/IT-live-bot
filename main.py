import asyncio,os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher,F
from aiogram.filters import Command
from aiogram.types import Message
from buttons import btn, kurslar, mentorlar, admin_kb

load_dotenv()

TOKEN =os.getenv("BOT_TOKEN")

admin_id=7258020380

dp = Dispatcher()
bot=Bot(token=TOKEN)


# Command handler
@dp.message(Command("start"))
async def command_start_handler(message: Message) -> None:
    await message.answer("Salom👋 ITga tayyormisiz ❗️ITlive Academy sizni kelajak kasblariga tayyorlaydi,boshlash uchun quyidagi tugmalardan,"
"birini,tanlang⬇️",reply_markup=btn)


@dp.message(F.text=="💻IT LIVE o'quv markazi haqida")
async def info(msg:Message):
    await msg.answer("""IT LIVE Academy – bu IT sohasiga kirishni istagan barcha yoshlar uchun zamonaviy ta’lim markazi. Biz sizga Foundation, Frontend, Backend dasturlash hamda IT English bo‘yicha kurslar taklif etamiz. Ta’lim milliy va xalqaro standartlar asosida, amaliyotga yo‘naltirilgan dasturlar bilan olib boriladi.""")


@dp.message(F.text=="📚Kurslar")
async def courses(msg:Message):
    await msg.answer("Bizning kurslar",reply_markup=kurslar)


@dp.message(F.text=="🔙Orqaga")
async def back(msg:Message):
    await msg.answer("Asosiy menyu",reply_markup=btn)

@dp.message(F.text=="👤Mentorlar")
async def info(msg:Message):
    await msg.answer("""👨‍🏫 IT LIVE Academy mentorlar jamoasi — bu zamonaviy IT yo‘nalishlari bo‘yicha o‘rgatadigan tajribali dasturchilar va mutaxassislardir. Ular sizga dasturlash, mobil ilovalar yaratish va real loyiha ko‘nikmalarini o‘rgatadi. Kurs davomida mentor bilan amaliy mashg‘ulotlar orqali bilimlaringizni mustahkamlaysiz""",reply_markup=mentorlar)



@dp.message(F.text=="📍Lokatsiyamiz")
async def info(msg:Message):
    await msg.answer("Bizning Lokatsiyamiz")
    await msg.answer_location(40.497406291953574, 68.76734841525737)



@dp.message(F.text=="🤖Robotexnika")
async def info(msg:Message):
    await msg.answer("""Robotexnika kurslari bolalar, o‘smirlar va kattalar uchun mos bo‘lishi mumkin. Ularda siz robototexnika asoslarini, elektronika va dasturlashni, shuningdek aqlli robotlar yaratishni o‘rganasiz
    🤖 Robotexnika — bu robotlarni yaratish, dasturlash va boshqarish bilan shug‘ullanuvchi ilm-texnika sohasi. Bu soha mexanika, elektronika va dasturlash bilimlarini birlashtirib, sizga zamonaviy texnologiyalarni amaliyotda qo‘llash imkonini beradi. Robotexnika darslarida siz robotlarni loyihalash, ularni qurish va dasturlashni o‘rganasiz.""")


@dp.message(F.text=="📂Foundation")
async def info(msg:Message):
    await msg.answer("""Foundation (IT Foundation) — bu axborot texnologiyalari sohasiga kirish uchun mo‘ljallangan boshlang‘ich va tayyorlov kursi bo‘lib, IT’ni mutlaqo noldan boshlayotganlar uchun ishlab chiqilgan. Ushbu kurs IT sohasida muvaffaqiyatli faoliyat boshlash uchun zarur bo‘lgan asosiy bilimlar, tushunchalar va amaliy ko‘nikmalarni bosqichma-bosqich o‘rgatadi
    Foundation (IT Foundation) — bu IT sohasiga kirish uchun eng muhim va zarur bosqichdir. Ushbu kurs orqali o‘quvchi IT’ga mustahkam poydevor qo‘yadi va kelajakda professional IT mutaxassisi bo‘lish yo‘lida ishonch bilan harakat qiladi.""")


@dp.message(F.text=="📊Frontend")
async def info(msg:Message):
    await msg.answer("""Frontend dasturlash — bu veb-sayt va veb-ilovalarning foydalanuvchi ko‘radigan va bevosita ishlatadigan qismini yaratish bilan shug‘ullanuvchi IT yo‘nalishidir. Ya’ni, foydalanuvchi brauzer orqali ko‘radigan dizayn, tugmalar, menyular, sahifalar va interaktiv elementlarning barchasi frontend dasturchi tomonidan yaratiladi.
Frontend dasturchining asosiy vazifasi — chiroyli, qulay, tez ishlaydigan va tushunarli interfeys yaratishdir.Frontend dasturlash — bu kreativlik va texnologiyani birlashtirgan zamonaviy IT kasbidir. Ushbu yo‘nalish orqali siz veb-olamdagi foydalanuvchilar ko‘radigan barcha interfeyslarni yaratishni o‘rganasiz va IT sohasida mustahkam o‘rin egallashingiz mumkin.""")


@dp.message(F.text=="🔍Backend")
async def info(msg:Message):
    await msg.answer("""Backend dasturlash — bu veb-sayt yoki ilovaning foydalanuvchi ko‘rmaydigan, ammo ishlashini ta’minlaydigan qismi bilan shug‘ullanuvchi IT yo‘nalishidir. Backend orqali ma’lumotlar bazasi, server, API, autentifikatsiya va ilovaning barcha mantiqiy operatsiyalari boshqariladi.
Oddiy qilib aytganda, frontend — foydalanuvchi ko‘radi, backend — sayt ishlashini ta’minlaydi.Backend dasturlash — bu veb va mobil ilovalarning yuragi bo‘lgan IT yo‘nalishidir. Ushbu kurs orqali siz foydalanuvchi ko‘rmaydigan, ammo sayt va ilovaning ishlashini ta’minlaydigan barcha tizimlarni yaratishni o‘rganasiz. Backend dasturchi sifatida siz IT’ning eng talab yuqori va murakkab sohalaridan birida ishlash imkoniyatiga ega bo‘lasiz.""")


@dp.message(F.text=="🧾Buxgalteriya")
async def info(msg:Message):
    await msg.answer("""Buxgalteriya — bu korxona, tashkilot yoki shaxsiy biznesning moliyaviy hisobi, daromad va xarajatlarni qayd etish, soliq va moliyaviy hisobotlarni tayyorlash bilan shug‘ullanuvchi soha. Buxgalteriya mutaxassisi moliyaviy jarayonlarni nazorat qiladi, hisobotlarni to‘g‘ri yuritadi va rahbariyatni moliyaviy qarorlar qabul qilishda qo‘llab-quvvatlaydi.

Buxgalteriya kursi orqali o‘quvchilar moliyaviy tizimlarni to‘liq tushunish, soliq va hisob-kitoblarni yuritish, elektron buxgalteriya dasturlaridan foydalanish kabi amaliy ko‘nikmalarni egallaydilar.
Buxgalteriya kursi — bu moliya va hisob-kitoblarni puxta tushunish, biznes jarayonlarini boshqarish va moliyaviy mas’uliyatni olishga tayyorlovchi yo‘nalishdir. Ushbu kurs orqali siz korxona moliyaviy tizimlarini boshqarish, soliq va hisob-kitoblarni yuritish, elektron dasturlar orqali amaliy ishlarni bajarish ko‘nikmalariga ega bo‘lasiz va IT bilan birlashtirilgan moliyaviy mutaxassis sifatida professional faoliyat yurita olasiz.""")


@dp.message(F.text=="🙂Haydarov Jasur")
async def info(msg:Message):
    await msg.answer("""Men Haydarov Jasur, IT sohasida faoliyat yurituvchi ustozman. O‘quvchilarga texnik mavzularni amaliy misollar va real loyihalar asosida tushuntirishga e’tibor beraman. Murakkab tushunchalarni sodda va tushunarli tilda, bosqichma-bosqich izohlashni muhim deb bilaman. Bot mening yordamchim sifatida ishlasin: dasturlash bo‘yicha savollarga aniq va mantiqli javob bersin, kod yozishda yo‘l-yo‘riq ko‘rsatsin hamda xatolar sababini tushuntirib bersin. Javoblar o‘zbek tilida, zarur joylarda IT terminlari qo‘llangan holda bo‘lsin. Keraksiz cho‘zilishlardan qochilgan, lekin mazmunli va foydali javoblar berilishi lozim. Foydalanuvchining bilim darajasiga qarab tushuntirish uslubi moslashtirilsin""")


@dp.message(F.text=="🫡Qambarov Vohidjon")
async def info(msg:Message):
    await msg.answer("""Men Qambarov Vohidjon, IT yo‘nalishida ta’lim beruvchi ustozman. Dars jarayonida nazariya va amaliyotni uyg‘unlashtirishga alohida ahamiyat beraman. Har bir mavzu real misollar, kichik loyihalar va kod parchalari orqali tushuntirilishi tarafdoriman. Bot mening raqamli yordamchim sifatida ishlasin: o‘quvchilarning savollariga texnik jihatdan to‘g‘ri va tushunarli javob bersin, muammolarni tahlil qilib, yechim taklif qilsin. Muloqot o‘zbek tilida olib borilsin, IT atamalar o‘rinli va me’yorida qo‘llanilsin. Javoblar lo‘nda, tizimli va foydalanuvchining tayyorgarlik darajasiga mos bo‘lishi kerak. Zarur hollarda murakkab tushunchalar soddalashtirib izohlansin""")

@dp.message(F.text=="🔙Orqaga")
async def back(msg:Message):
    await msg.answer("Asosiy menyu",reply_markup=btn)


@dp.message(F.text=="😗Farxodov Islom")
async def info(msg:Message):
    await msg.answer("""Men Valijonov Sardor, IT sohasida dars beraman va bilim berishda tizimli yondashuvni ustun qo‘yaman. Har bir tushuncha aniq maqsad bilan izohlanishi, o‘quvchi uni qayerda va qanday qo‘llashini anglab yetishi muhim deb hisoblayman. Bot ta’lim jarayonida menga ko‘makchi bo‘lsin: savollarga faqat javob berib qolmasdan, fikrlashga undasin, muammoni bosqichlarga ajratib yechishni ko‘rsatsin. Muloqot o‘zbek tilida olib borilsin, tushuntirishlar esa soddadan murakkabga tamoyili asosida qurilsin. Javoblar lo‘nda, ammo chuqur mazmunga ega bo‘lsin; o‘quvchi darajasiga qarab yondashuv moslashtirilsin.""")


@dp.message(F.text=="😎Isroilov Ravshan")
async def info(msg:Message):
    await msg.answer("""Men Isroilov Ravshan, IT yo‘nalishida ta’lim beruvchi mutaxassisman. Dars berishda eng muhim tamoyilim — tushunish va qo‘llay olishdir. Shuning uchun har bir mavzu amaliy vazifalar, real muammolar va bosqichli yechimlar orqali yoritilishi kerak deb hisoblayman. Bot mening yordamchim sifatida o‘quvchilarga yo‘nalish beruvchi rolni bajarsin: tayyor javobdan ko‘ra, to‘g‘ri savollar orqali mustaqil fikrlashga o‘rgatsin. Muloqot aniq, sokin va professional ohangda olib borilsin. Javoblar o‘zbek tilida, texnik terminlar esa faqat zarur joylarda ishlatilsin. O‘quvchining darajasi inobatga olinib, tushuntirish chuqurligi moslashtirilsin""")


@dp.message(F.text=="🤩Anorboyev Asilbek")
async def info(msg:Message):
    await msg.answer("""Men Anorboyev Asilbek, IT sohasida ustozlik qilaman va bilim berishda amaliy natijani birinchi o‘ringa qo‘yaman. O‘quvchi faqat nazariyani bilib qolmasdan, uni real vazifalarda qo‘llay olishi men uchun muhim. Shuning uchun tushuntirishlar qisqa, aniq va kodga tayangan bo‘lishi kerak deb hisoblayman. Bot menga yordamchi sifatida xizmat qilsin: masalalarni tahlil qilsin, to‘g‘ri yechim yo‘lini ko‘rsatsin va o‘quvchini mustaqil ishlashga undasin. Muloqot o‘zbek tilida olib borilsin, texnik terminlar joyida va ortiqcha murakkablashtirmasdan ishlatilsin. Har bir javob foyda berishi va amaliy qiymatga ega bo‘lishi kerak""")


@dp.message(F.text=="admin")
async def admin_menu(msg:Message):
    await msg.answer("Admin nega kirib kelding yoqmayabsan.",reply_markup=admin_kb)
@dp.message(Command("admin"))
async def admin_menu(msg:Message):
    if msg.from_user.id==admin_id:
        await msg.answer("Assalomu alaykum admin",reply_markup=admin_kb)
    else:
        await msg.answer("Sen admin bo'lmasang bu yer sening joying emas")

@dp.message(lambda messeage: messeage.contact is not None)
async def send_phone_to_admin(msg:Message):
    await msg.answer("Tez orada siz bilan aloqaga chiqamiz")
    phone=msg.contact.phone_number
    name=msg.from_user.full_name
    await bot.send_message(admin_id, f"ism:{name}\nRaqami:{phone}")

# Run the bot
async def main() -> None:
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__=="__main__":
    asyncio.run(main())