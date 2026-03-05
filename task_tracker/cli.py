def main():
    while True:
        print("\n=== Task Tracker ===")
        print("1) Add task")
        print("2) List tasks")
        print("3) Mark task as done")
        print("4) Delete task")
        print("0) Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            print("TODO: Add task")
        elif choice == "2":
            print("TODO: List tasks")
        elif choice == "3":
            print("TODO: Mark task as done")
        elif choice == "4":
            print("TODO: Delete task")
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 0–4.")


if __name__ == "__main__":
    main()