
import os
import asyncio
from aiogram import Bot, Dispatcher, types
from openai import OpenAI

# берём токены из переменных окружения (Railway / .env)
TG_TOKEN = os.getenv("TG_TOKEN")
OPENAI_KEY = os.getenv("OPENAI_KEY")

bot = Bot(token=TG_TOKEN)
dp = Dispatcher()
client = OpenAI(api_key=OPENAI_KEY)

SYSTEM_PROMPT = "Ты дружелюбный, умный ассистент. Отвечай кратко и по делу, без воды."

@dp.message()
async def handle_message(message: types.Message):
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": message.text}
            ]
        )

        await message.answer(response.choices[0].message.content)

    except Exception as e:
        await message.answer("Ошибка при обработке запроса 😢")

        print("ERROR:", e)

async def main():
    print("Bot is running...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())