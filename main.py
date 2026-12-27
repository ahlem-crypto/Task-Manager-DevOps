
from task_manager.storage import load_tasks, save_tasks
from task_manager.add_list import add_task, list_tasks
from task_manager.update_complete import update_task, complete_task
from task_manager.delete_search import delete_task, search_tasks


def main():
    tasks = load_tasks()

    while True:
        print("\n===== TASK MANAGER =====")
        print("1. Add Task")
        print("2. List Tasks")
        print("3. Update Task")
        print("4. Complete Task")
        print("5. Delete Task")
        print("6. Search Task")
        print("0. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            title = input("Task title: ")
            description = input("Description: ")
            tasks = add_task(tasks, title, description)
            save_tasks(tasks)

        elif choice == "2":
            list_tasks(tasks)

        elif choice == "3":
            task_id = int(input("Task ID: "))
            title = input("New title: ")
            tasks = update_task(tasks, task_id, title)
            save_tasks(tasks)

        elif choice == "4":
            task_id = int(input("Task ID: "))
            tasks = complete_task(tasks, task_id)
            save_tasks(tasks)

        elif choice == "5":
            task_id = int(input("Task ID: "))
            tasks = delete_task(tasks, task_id)
            save_tasks(tasks)

        elif choice == "6":
            keyword = input("Search keyword: ")
            results = search_tasks(tasks, keyword)
            list_tasks(results)

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()