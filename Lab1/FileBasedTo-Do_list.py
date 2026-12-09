def load_todos():
    try:
        with open("todos.txt", "r") as file:
            return [line.strip() for line in file]
    except FileNotFoundError:
        return []
def add_todo(todos):
    task = input("Enter a to-do item: ")
    todos.append(task)
    with open("todos.txt", "w") as file:
        for item in todos:
            file.write(item + "\n")
    print("To-do item added!")
def view_todos(todos):
    if not todos:
        print("No to-do items found.")
    else:
        print("\nYour To-Do List:")
        for i, item in enumerate(todos, start=1):
            print(f"{i}. {item}")
def main():
    todos = load_todos()
    while True:
        print("\n TO-DO LIST ")
        print("1. Add")
        print("2. View")
        print("3. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            add_todo(todos)
        elif choice == "2":
            view_todos(todos)
        elif choice == "3":
            print("Exiting To-Do List.")
            break
        else:
            print("Invalid choice! Please try again.")
main()
