from task_manager import add_task, list_tasks, complete_task, delete_task

def menu():
    print("\nTask Tracker")
    print("1. Add Task")
    print("2. List Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")

while True:
    menu()
    choice = input("Choose: ").strip()

    if choice == "1":
        title = input("Title: ").strip()
        desc = input("Description (optional): ").strip()
        add_task(title, desc)

    elif choice == "2":
        list_tasks()

    elif choice == "3":
        task_id = input("Task ID: ").strip()
        complete_task(task_id)

    elif choice == "4":
        task_id = input("Task ID: ").strip()
        delete_task(task_id)

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid option.")
