from database.models import Task, engine, SessionLocal
from sqlalchemy import select
def add_new_task(data):
    new_task = data["new_task"]

    with SessionLocal() as session:
        task = Task(title=new_task)
        session.add(task)
        session.commit()



def show_all_task_from_db():

    with SessionLocal() as session:
        tasks = session.execute(select(Task)).scalars().all()
        return tasks

def get_task_id_for_delete(data):
    task_id = data["task_id"]
    with SessionLocal() as session:
        task = session.get(Task, task_id)
        session.delete(task)
        session.commit()

def get_task_id_for_complete(data):
    task_id = data["task_id"]

    with SessionLocal() as session:
        task = session.get(Task, task_id)
        if task is None:
            print(f"Задача с ID {task_id} не найдена")
            return

        task.is_done = True
        session.add(task)
        session.commit()

