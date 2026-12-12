import asyncio

from datetime import datetime, timedelta
from datetime import datetime
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

API_TOKEN = '9129241949:AAG8QFu0d4Mua5yaRja3Tq_v-woBQTKtlJU'

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

kb = ReplyKeyboardMarkup(
    keyboard=[
          [KeyboardButton(text="Расписание на сегодня")], 
          [KeyboardButton(text="Расписание на завтра")]],
    resize_keyboard=True
)

current_week = "числитель"

schedule_numerator = {

 "Monday":(
        "1. **Информатика** - *Косов М.А.* (103/7)\n\n"
        "2. **Английский язык** - *Колмакова С.А.* (213/8)\n\n"
        "3. **История** - *Пинифорова А.И.* (218/9)\n\n"
        "4. **Математика** - *Арсенина В.Н.* (210а/9)\n\n"
    ),
     "Tuesday":(
        "1. **Математика** - *Арсенина В.Н.* (210а/9)\n\n"
        "2. **Физическая культура** - *Куракулов Ю.А.*\n\n"
        "3. **Информатика** - *Косов М.А.* (103/7)\n\n"
        "4.  *Окно(нет пары)*\n\n"
    ),
    "Wednesday":(
        "1. **Химия** - *Космач А.В.* (204/9)\n\n"
        "2. **Русский язык** - *Давитадзе Н.В.* (205/9)\n\n"
        "3. **Литература** - *Перегон Н.К.* (215/9)\n\n"
        "4. **География** - *Скларенко С.А.* (211/9)\n\n"
   ),
   "Thursday":(
      "1. *Окно(нет пары)*\n\n"
      "2. **Основы безопасности** - *Мазурик М.А.* (219/8)\n\n"
      "3. **Математика** - *Арсенина В.Н.* (210а/9)\n\n"
      "4  **Физика** - *Радочинская В.В.* (220/9)\n\n"
   ),
   "Friday":(
    "1. *Окно(нет пары)*\n\n"
    "2. *Окно(нет пары)*\n\n"
    "3. **Обществознание** - *Очигова С.И* (219/8)\n\n"
    "4. *Окно(нет пары)*\n\n"
  ),

   "Saturday":(
   "***На сегодня пар нет.***"
  ),
 }

schedule_denominator = {

"Monday":(
        "1. **Информатика** - *Косов М.А.* (103/7)\n\n"
        "2. **Английский язык** - *Колмакова С.А.* (213/8)\n\n"
        "3. **История** - *Пинифорова А.И.* (218/9)\n\n"
        "4. **Математика** - *Арсенина В.Н.* (210а/9)\n\n"
    ),
     "Tuesday":(
        "1. **Математика** - *Арсенина В.Н.* (210а/9)\n\n"
        "2. **Физическая культура** - *Куракулов Ю.А.*\n\n"
        "3. **Информатика** - *Косов М.А.* (103/7)\n\n"
        "4. **Химия** - *Космач А.В.* (204/9)\n\n"
    ),
    "Wednesday":(
        "1. **Химия** - *Космач А.В.* (204/9)\n\n"
        "2. **Русский язык** - *Давитадзе Н.В.* (205/9)\n\n"
        "3. **Литература** - *Перегон Н.К.* (215/9)\n\n"
        "4. **Физика** - *Радочинская В.В.* (220/9)\n\n"
   ),
   "Thursday":(
      "1. *Окно(нет пары)*\n\n"
      "2. **Информатика** - *Косов М.А.* (103/7)\n\n"
      "3. **Математика** - *Арсенина В.Н.* (210а/9)\n\n"
      "4  **Физика** - *Радочинская В.В.* (220/9)\n\n"
   ),
   "Friday":(
    "1. *Окно(нет пары)*\n\n"
    "2. **Английский язык** - *Колмакова С.А.* (213/8)\n\n"
    "3. **Обществознание** - *Очигова С.И* (219/8)\n\n"
    "4. **Литература** - *Перегон Н.К.* (215/9)\n\n"
  ),

   "Saturday":(
   "***На сегодня пар нет.***"
  ),
 }


@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        f"Привет, {message.from_user.first_name}! Нажми на кнопку ниже, чтобы узнать расписание.", 
        reply_markup=kb
    )


@dp.message(lambda message: message.text == "Расписание на сегодня")
async def show_schedule(message: types.Message):
    today_date = datetime.now()
    today_en = today_date.strftime("%A")
    
    start_date = datetime(2026,9,1)
    delta = today_date - start_date 
    days_passed = delta.days
    week_number = days_passed // 7

    if week_number % 2 == 0:
        current_week = "числитель"
        today_schedule = schedule_numerator.get(today_en, "На сегодня пар нет.")
    else:
        current_week = "знаменатель" 
        today_schedule = schedule_denominator.get(today_en, "На сегодня пар нет.")

    response_text = (
        f"*Сегодня {today_en} ({current_week})*\n\n"
        f"{today_schedule}"
    )
   
    await message.answer(response_text, parse_mode="Markdown")

@dp.message(lambda message: message.text == "Расписание на завтра")
async def show_schedule_tomorrow(message: types.Message):
    tomorrow_date = datetime.now() + timedelta(days=1)
    tomorrow_en = tomorrow_date.strftime("%A")
    
    start_date = datetime(2026,9,1)
    delta = tomorrow_date - start_date 
    week_number = delta.days // 7

    if week_number % 2 == 0:
        current_week = "числитель"
        day_schedule = schedule_numerator.get(tomorrow_en, "На завтра пар нет.")
    else:
        current_week = "знаменатель" 
        day_schedule = schedule_denominator.get(tomorrow_en, "На завтра пар нет.")

    response_text = (
        f"*Завтра {tomorrow_en} ({current_week})*\n\n"
        f"{day_schedule}"
    )
   
    await message.answer(response_text, parse_mode="Markdown")


async def main():
    print("Бот запущен и работает! Иди в Telegram и напиши /start")
    await dp.start_polling(bot)

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот выключен")