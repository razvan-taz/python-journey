def main():
    tasks = []  

    while True:
        print("=== Task Tracker ===")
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
            
            raw = input("Task number(s) to delete (e.g., 2 or 1,2,3): ").strip()
            
            if raw == "":
                print("No input provided.")
                continue
            
            parts = [p.strip() for p in raw.split(",") if p.strip() != ""]
            if not parts:
                print("No valid numbers found.")
                continue
            
            numbers = []
            invalid_parts = []
            
            for p in parts:
                if not p.isdigit():
                    invalid_parts.append(p)
                    continue
                numbers.append(int(p))
                
            if invalid_parts:
                print(f"Invalid entries (not numbers): {', '.join(invalid_parts)}")
                continue

            out_of_range = [n for n in numbers if n < 1 or n > len(tasks)]
            if out_of_range:
                print(f"Out of range (valid is 1..{len(tasks)}): {out_of_range}")
                continue

            unique_numbers = sorted(set(numbers), reverse=True)

            print("You are about to delete:")
            for n in unique_numbers:
                print(f"  {n}. {tasks[n + 1]['title']}")

            confirm = input("Are you sure? (y/n): ").strip().lower()
            if confirm != "y":
                print("Delete cancelled.")
                continue

            for n in unique_numbers:
                tasks.pop(n - 1)

            print(f"Deleted {len(unique_numbers)} task(s).")

        elif choice in ("0", "q"):
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 0–4.")


if __name__ == "__main__":
    main()