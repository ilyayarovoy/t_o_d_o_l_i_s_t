from aiogram import Router
from aiogram.types import CallbackQuery, Message

from aiogram.fsm.context import FSMContext
from states.new_taks import NewTask, DeleteTask, CompleteTask

from database.service import add_new_task, show_all_task_from_db, get_task_id_for_delete, get_task_id_for_complete


router = Router()

@router.callback_query(lambda c: c.data == "menu:add")
async def add_task(callback: CallbackQuery, state: FSMContext):
    await callback.message.answer("Введите задачу: ")
    await state.set_state(NewTask.waiting_for_task)
    await callback.answer()

@router.message(NewTask.waiting_for_task)
async def get_new_task(message: Message, state: FSMContext):
    await state.update_data(new_task=message.text)
    data = await state.get_data()
    add_new_task(data=data)
    await message.answer(f'Задача "{data["new_task"]}" добавлена')

@router.callback_query(lambda c: c.data == "menu:all_tasks")
async def show_all_task(callback: CallbackQuery):
    tasks = show_all_task_from_db()
    if not tasks:
        await callback.message.answer("Задач пока нет")
        await callback.answer()
        return
    msg = "Ваши задачи: \n"
    for t in tasks:
        status = "✅" if t.is_done else "❌"
        msg += f"{t.id}. {status} {t.title} \n"

    await callback.message.answer(msg)
    await callback.answer()


@router.callback_query(lambda c: c.data == "menu:delete")
async def delete_task(callback: CallbackQuery, state: FSMContext):
    await callback.message.answer("Введите номер задачи: ")
    await state.set_state(DeleteTask.waiting_for_task_id)
    await callback.answer()

@router.message(DeleteTask.waiting_for_task_id)
async def get_id_task_for_delete(message: Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("❌ Пожалуйста, введите число, а не буквы или символы.")
        return

    task_id = int(message.text)
    await state.update_data(task_id=task_id)
    data = await state.get_data()
    get_task_id_for_delete(data)
    await message.answer(f'Задача "{data["task_id"]}" удалена')


@router.callback_query(lambda c: c.data == "menu:complete")
async def complete_task(callback: CallbackQuery, state: FSMContext):
    await callback.message.answer("Введите номер задачи: ")
    await state.set_state(CompleteTask.waiting_for_task_id)
    await callback.answer()

@router.message(CompleteTask.waiting_for_task_id)
async def get_id_task_for_complete(message: Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("❌ Пожалуйста, введите число, а не буквы или символы.")
        return

    task_id = int(message.text)
    await state.update_data(task_id=task_id)
    data = await state.get_data()
    get_task_id_for_complete(data)
    await message.answer(f'Задача "{data["task_id"]}" выполнена')