
from storage import load_tasks, save_tasks


def add_task(title, description, priority):
    tasks = load_tasks()

    task = {
        "id": len(tasks) + 1,
        "title": title,
        "description": description,
        "priority": priority,
        "status": "pending"
    }

    tasks.append(task)
    save_tasks(tasks)



def list_tasks():
    tasks = load_tasks()

    if not tasks:
        print("No tasks found.")
        return

    for task in tasks:
        print(
            f"{task['id']} - {task['title']} | "
            f"{task['priority']} | {task['status']}"
        )



def mark_done(task_id):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["status"] = "done"
            save_tasks(tasks)
            return


def delete_task(task_id):
    tasks = load_tasks()

    tasks = [task for task in tasks if task["id"] != task_id]

    save_tasks(tasks)
