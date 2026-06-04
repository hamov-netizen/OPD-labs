import logging
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

TOKEN = "8823270060:AAEb5NHRFG_U6Gb2HYY6L_fIkRvRNoWjDd8"

logging.basicConfig(level=logging.INFO)

bot = Bot(token=TOKEN)
dp = Dispatcher()

tamagochi_data = {}

async def decrease_needs():
    while True:
        await asyncio.sleep(30)
        for user_id in list(tamagochi_data.keys()):
            needs = tamagochi_data[user_id]
            needs['еда'] = max(0, needs['еда'] - 5)
            needs['питье'] = max(0, needs['питье'] - 5)
            needs['игры'] = max(0, needs['игры'] - 5)

            if needs['еда'] <= 0 or needs['питье'] <= 0 or needs['игры'] <= 0:
                del tamagochi_data[user_id]
                try:
                    await bot.send_message(user_id,
                                           "😭 Ваш Тамагочи умер от голода/жажды/скуки... Начните заново командой /start_game")
                except:
                    pass

async def on_startup():
    asyncio.create_task(decrease_needs())

@dp.message(Command('start', 'help'))
async def process_start_command(message: types.Message):
    await message.reply(
        "🐹 Привет! Это игра Тамагочи.\n"
        "Команды:\n"
        "/start_game - завести нового питомца\n"
        "/status - проверить состояние\n"
        "/eat - покормить (+20 еды)\n"
        "/drink - напоить (+20 питья)\n"
        "/play - поиграть (+20 игр)\n"
        "/stop - удалить питомца"
    )

@dp.message(Command('start_game'))
async def create_tamagochi(message: types.Message):
    user_id = message.from_user.id
    if user_id in tamagochi_data:
        await message.reply("У вас уже есть живой тамагочи! Покормите/напоите/поиграйте с ним.")
    else:
        tamagochi_data[user_id] = {
            'еда': 100,
            'питье': 100,
            'игры': 100
        }
        await message.reply(
            "🎉 Вы завели нового Тамагочи! Он голоден, хочет пить и играть. Используйте /status для проверки.")

@dp.message(Command('status'))
async def show_status(message: types.Message):
    user_id = message.from_user.id
    if user_id not in tamagochi_data:
        await message.reply("У вас нет живого тамагочи. Создайте командой /start_game")
        return

    needs = tamagochi_data[user_id]
    status_text = f"🍔 Еда: {needs['еда']}\n💧 Питьё: {needs['питье']}\n🎮 Игры: {needs['игры']}"
    await message.reply(f"Состояние вашего Тамагочи:\n{status_text}")

@dp.message(Command('eat'))
async def feed(message: types.Message):
    user_id = message.from_user.id
    if user_id not in tamagochi_data:
        await message.reply("Сначала заведите тамагочи командой /start_game")
        return

    tamagochi_data[user_id]['еда'] = min(100, tamagochi_data[user_id]['еда'] + 20)
    await message.reply("🍽️ Вы покормили Тамагочи! +20 еды")

@dp.message(Command('drink'))
async def drink(message: types.Message):
    user_id = message.from_user.id
    if user_id not in tamagochi_data:
        await message.reply("Сначала заведите тамагочи командой /start_game")
        return

    tamagochi_data[user_id]['питье'] = min(100, tamagochi_data[user_id]['питье'] + 20)
    await message.reply("🥤 Вы напоили Тамагочи! +20 питья")

@dp.message(Command('play'))
async def play(message: types.Message):
    user_id = message.from_user.id
    if user_id not in tamagochi_data:
        await message.reply("Сначала заведите тамагочи командой /start_game")
        return

    tamagochi_data[user_id]['игры'] = min(100, tamagochi_data[user_id]['игры'] + 20)
    await message.reply("🎾 Вы поиграли с Тамагочи! +20 к настроению")

@dp.message(Command('stop'))
async def stop_game(message: types.Message):
    user_id = message.from_user.id
    if user_id in tamagochi_data:
        del tamagochi_data[user_id]
        await message.reply("👋 Тамагочи удалён. Чтобы завести нового, наберите /start_game")
    else:
        await message.reply("У вас и так нет активного тамагочи.")

async def main():
    await on_startup()
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())