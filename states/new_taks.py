from aiogram.fsm.state import StatesGroup, State

class NewTask(StatesGroup):
    waiting_for_task = State()


class DeleteTask(StatesGroup):
    waiting_for_task_id = State()

class CompleteTask(StatesGroup):
    waiting_for_task_id = State()
