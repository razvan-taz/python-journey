import json
from pathlib import Path


def add_task(tasks, file_path):
    """Prompt for a title and append a new task."""
    title = input("Task title: ").strip()
    if title == "":
        print("Task title cannot be empty.")
        return
    tasks.append({"title": title, "done": False})
    save_tasks(tasks, file_path)
    print("Task added.")


def list_tasks(tasks):
    """Print all tasks with an index and done/undone status."""
    if not tasks:
        print("No tasks yet.")
        return

    for i, task in enumerate(tasks, start=1):
        status = "✅" if task["done"] else "⬜"
        print(f"{i}. {status} {task['title']}")


def mark_done(tasks, file_path):
    """Mark one task as done by its 1-based number."""
    if not tasks:
        print("No tasks to mark as done.")
        return

    task_number_str = input("Task number to mark as done: ").strip()

    if not task_number_str.isdigit():
        print("Please enter a valid number.")
        return

    task_number = int(task_number_str)
    if task_number < 1 or task_number > len(tasks):
        print("Task number out of range.")
        return

    tasks[task_number - 1]["done"] = True
    save_tasks(tasks, file_path)
    print("Task marked as done.")


def delete_task(tasks, file_path):
    """Delete one task by its 1-based number (with confirmation)."""
    if not tasks:
        print("No tasks to delete.")
        return

    task_number_str = input("Task number to delete: ").strip()

    if not task_number_str.isdigit():
        print("Please enter a valid number.")
        return

    task_number = int(task_number_str)
    if task_number < 1 or task_number > len(tasks):
        print("Task number out of range.")
        return

    confirm = input("Are you sure? (y/n): ").strip().lower()
    if confirm != "y":
        print("Delete cancelled.")
        return

    deleted = tasks.pop(task_number - 1)
    save_tasks(tasks, file_path)
    print(f"Deleted: {deleted['title']}")


def load_tasks(file_path):
    """Load tasks from a JSON file. If missing/empty, return an empty list."""
    path = Path(file_path)

    if not path.exists():
        return []

    try:
        text = path.read_text(encoding="utf-8").strip()
        if text == "":
            return []
        data = json.loads(text)

        if not isinstance(data, list):
            print("Warning: tasks file is not a list. Starting fresh.")
            return []

        tasks = []
        for item in data:
            if not isinstance(item, dict):
                continue
            title = item.get("title")
            done = item.get("done", False)
            if isinstance(title, str) and title.strip() != "":
                tasks.append({"title": title, "done": bool(done)})
        return tasks

    except (OSError, json.JSONDecodeError) as e:
        print(f"Warning: could not load tasks ({e}). Starting fresh.")
        return []


def save_tasks(tasks, file_path):
    """Save tasks to a JSON file (pretty-printed)."""
    path = Path(file_path)
    try:
        path.write_text(json.dumps(tasks, indent=2), encoding="utf-8")
    except OSError as e:
        print(f"Warning: could not save tasks ({e}).")


def main():
    file_path = "tasks.json"
    tasks = load_tasks(file_path)

    while True:
        print("\n=== Task Tracker ===")
        print("1) Add task")
        print("2) List tasks")
        print("3) Mark task as done")
        print("4) Delete task")
        print("0) Exit (or q)")

        choice = input("Choose an option: ").strip().lower()

        if choice == "1":
            add_task(tasks, file_path)
        elif choice == "2":
            list_tasks(tasks)
        elif choice == "3":
            mark_done(tasks, file_path)
        elif choice == "4":
            delete_task(tasks, file_path)
        elif choice in ("0", "q"):
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 0–4.")


if __name__ == "__main__":
    main()