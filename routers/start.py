from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command
from keyboard.main_menu import main_menu_keyboard



router = Router()


@router.message(Command("start"))
async def start_handler(message: Message):
    username = message.from_user.username or message.from_user.first_name
    await message.answer(f"Привет {username} 😃", reply_markup=main_menu_keyboard())