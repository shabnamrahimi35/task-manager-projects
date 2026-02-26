
from task_manager import add_task, list_tasks, mark_done, delete_task


while True:
    print("\n****  WELCOME TO YOUR TASK MANAGER  ****)
    print("\n1. Add task")
    print("2. List tasks")
    print("3. Mark task as done")
    print("4. Delete task")
    print("5. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        title = input("Title: ")
        description = input("Description: ")
        priority = input("Priority (low/medium/high): ")
        add_task(title, description, priority)

    elif choice == "2":
        list_tasks()


    elif choice == "3":
        task_id = int(input("Enter the Task ID: "))
        mark_done(task_id)

    elif choice == "4":
        task_id = int(input("Enter the Task ID: "))
        delete_task(task_id)

    elif choice == "5":
        break

    else:
        print("It is Invalid choice! Try again")
