from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def main_menu_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Добавить задачу",
                    callback_data="menu:add"
                )
            ],
            [
                InlineKeyboardButton(
                    text="Выполнить задачу",
                    callback_data="menu:complete"
                )
            ],
            [
                InlineKeyboardButton(
                    text="Мои задачи",
                    callback_data="menu:all_tasks"
                )
            ],
            [
                InlineKeyboardButton(
                    text="Уалить задачу",
                    callback_data="menu:delete"
                )
            ]
        ]
    )