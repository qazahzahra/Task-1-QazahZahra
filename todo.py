"""
Project 1: The To-Do List
DecodeLabs - Python Programming Industrial Training Kit

A simple command-line to-do list that lets a user add tasks
and view them. Demonstrates: lists, .append(), for loops,
enumerate(), and basic program structure.
"""

# ---- Storage ----
# A single list holds every task. This is our "in-memory database".
my_tasks = []


def add_task():
    """Ask the user for a task description and store it in the list."""
    task = input("Enter a new task: ").strip()

    if task == "":
        print("Task cannot be empty. Nothing was added.\n")
        return

    my_tasks.append(task)
    print(f'Added: "{task}"\n')


def view_tasks():
    """Print every task currently stored, numbered for readability."""
    if not my_tasks:
        print("No tasks yet. Add one first!\n")
        return

    print("\n--- Your Tasks ---")
    for index, task in enumerate(my_tasks, start=1):
        print(f"{index}. {task}")
    print()


def show_menu():
    print("=== To-Do List ===")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Exit")


def main():
    while True:
        show_menu()
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1, 2, or 3.\n")


if __name__ == "__main__":
    main()