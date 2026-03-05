def main():
    tasks = []  

    while True:
        print("\n=== Task Tracker ===")
        print("1) Add task")
        print("2) List tasks")
        print("3) Mark task as done")
        print("4) Delete task")
        print("0) Exit")

        choice = input("Choose an option (0 or q to exit): ").strip().lower()

        if choice == "1":
            title = input("Task title: ").strip()
            if title == "":
                print("Task title cannot be empty.")
                continue
            tasks.append({"title": title, "done": False})
            print("Task added.")

        elif choice == "2":
            if not tasks:
                print("No tasks yet.")
                continue

            for i, task in enumerate(tasks, start=1):
                status = "✅" if task["done"] else "⬜"
                print(f"{i}. {status} {task['title']}")

        elif choice == "3":
            if not tasks:
                print("No tasks to mark as done.")
                continue

            task_number_str = input("Task number to mark as done: ").strip()

            if not task_number_str.isdigit():
                print("Please enter a valid number.")
                continue

            task_number = int(task_number_str)
            if task_number < 1 or task_number > len(tasks):
                print("Task number out of range.")
                continue

            tasks[task_number - 1]["done"] = True
            print("Task marked as done.")

        elif choice == "4":
            if not tasks:
                print("No tasks to delete.")
                continue

            task_number_str = input("Task number to delete: ").strip()

            if not task_number_str.isdigit():
                print("Please enter a valid number.")
                continue

            task_number = int(task_number_str)
            if task_number < 1 or task_number > len(tasks):
                print("Task number out of range.")
                continue
            
            confirm = input("Are you sure? (y/n): ").strip().lower()
            if confirm != "y":
                print("Delete cancelled.")
                continue

            deleted = tasks.pop(task_number - 1)
            print(f"Deleted: {deleted['title']}")

        elif choice in ("0", "q"):
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 0–4.")


if __name__ == "__main__":
    main()