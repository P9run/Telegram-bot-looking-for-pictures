import random
import aiogram
from aiogram.filters import Command
from aiogram import F
import asyncio
import requests
from aiogram.types import ReplyKeyboardRemove, ReplyKeyboardMarkup, KeyboardButton

TOKEN = '8033754008:AAHliH-FTBLu4x1wpMLKx751Ol0iZlnvQx8'

bot = aiogram.Bot(token=TOKEN)
dp = aiogram.Dispatcher(bot=bot)

@dp.message(Command("start"))
async def Hello(message: aiogram.types.Message):
    await message.answer(f'Привет, этот бот умеет искать изображения.\n Просто напиши, что тебя интересует:')


@dp.message(F.text)
async def Request_user(message: aiogram.types.Message):
    images = search(message.text)
    await message.answer(random.sample(images, 1) [0])

def search(q):
    api_key = 'AIzaSyANaq5A5jLePvq9y24wC8UOC_yldLHEdJ8'
    cx = 'c742fcf74fb2d44bd'
    params = {'q': f'{q}', 'num': 10, 'searchType': 'image', 'key': api_key, 'cx': cx, 'imgSize': 'large'}

    response = requests.get("https://www.googleapis.com/customsearch/v1", params=params)

    images = []

    if response.status_code == 200:
        data = response.json()
        for item in data.get('items', []):
            images.append(item.get('link'))
    elif response.status_code == 429:
        images.append('Вы привысили лимит в 100 запросов в сутки')

    else:
       images.append(f'Ошибка{response.status_code}')

    return images
    #Настроить перед тем как отправлять пользователю
    #print(random.sample(images, 1))

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())