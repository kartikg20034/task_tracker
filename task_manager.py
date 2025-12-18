from storage import load_tasks, save_tasks
import uuid

def add_task(title, desc=""):
    if not title:
        print("Empty title not allowed.")
        return

    tasks = load_tasks()
    task = {
        "id": str(uuid.uuid4())[:8],
        "title": title,
        "desc": desc,
        "done": False
    }
    tasks.append(task)
    save_tasks(tasks)
    print("Task added.")

def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks yet.")
        return

    for t in tasks:
        status = "Done" if t["done"] else "Pending"
        print(f"{t['id']} | {t['title']} | {status}")

def identify_task(value, tasks):
    # Try ID match first
    for t in tasks:
        if t["id"] == value:
            return t

    # Then try title match
    for t in tasks:
        if t["title"].lower() == value.lower():
            return t

    return None

def complete_task(value):
    tasks = load_tasks()
    task = identify_task(value, tasks)

    if not task:
        print("Task not found.")
        return

    task["done"] = True
    save_tasks(tasks)
    print("Completed.")

def delete_task(value):
    tasks = load_tasks()
    task = identify_task(value, tasks)

    if not task:
        print("Task not found.")
        return

    tasks.remove(task)
    save_tasks(tasks)
    print("Deleted.")
