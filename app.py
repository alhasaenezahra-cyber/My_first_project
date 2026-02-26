# Task Manager Project
my_tasks = []

def add_task(task_name):
    my_tasks.append(task_name)
    print(f"Success: {task_name} added to the list.")

def display_tasks():
    print("\n--- My Current Tasks ---")
    if not my_tasks:
        print("Your list is empty.")
    else:
        for index, task in enumerate(my_tasks, start=1):
            print(f"{index}. {task}")

# Test the program
add_task("Finish my first Python project")
add_task("Upload my work to GitHub")
display_tasks()
