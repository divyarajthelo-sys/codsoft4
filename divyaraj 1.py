from datetime import datetime

tasks = []

def add_task():
    name = input("Enter task name: ")
    priority = input("Priority (High/Medium/Low): ")
    deadline = input("Deadline (YYYY-MM-DD): ")
    tasks.append({"name": name, "priority": priority, "deadline": deadline})

def show_tasks():
    print("\nYour Tasks:")
    for task in tasks:
        deadline_date = datetime.strptime(task["deadline"], "%Y-%m-%d")
        status = "Overdue" if deadline_date < datetime.now() else "Pending"
        print(f"{task['name']} | {task['priority']} | {task['deadline']} | {status}")

while True:
    print("\n1. Add Task\n2. Show Tasks\n3. Exit")
    choice = input("Choose: ")
    if choice == "1":
        add_task()
    elif choice == "2":
        show_tasks()
    elif choice == "3":
        break
