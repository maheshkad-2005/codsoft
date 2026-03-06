import json
import os
import sys

# Constants
TASKS_FILE = "tasks.json"

# ANSI Color Codes for "Premium" CLI feel
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

def load_tasks():
    if os.path.exists(TASKS_FILE):
        try:
            with open(TASKS_FILE, 'r') as f:
                return json.load(f)
        except:
            return []
    return []

def save_tasks(tasks):
    with open(TASKS_FILE, 'w') as f:
        json.dump(tasks, f, indent=4)

def show_menu():
    print(f"\n{Colors.HEADER}{Colors.BOLD}--- TO-DO LIST MANAGER ---{Colors.ENDC}")
    print(f"{Colors.OKCYAN}1.{Colors.ENDC} View Tasks")
    print(f"{Colors.OKCYAN}2.{Colors.ENDC} Add Task")
    print(f"{Colors.OKCYAN}3.{Colors.ENDC} Update Task Status")
    print(f"{Colors.OKCYAN}4.{Colors.ENDC} Delete Task")
    print(f"{Colors.OKCYAN}5.{Colors.ENDC} Exit")
    print(f"{Colors.HEADER}{Colors.BOLD}--------------------------{Colors.ENDC}")

def list_tasks(tasks):
    if not tasks:
        print(f"\n{Colors.WARNING}Your to-do list is empty!{Colors.ENDC}")
        return

    print(f"\n{Colors.BOLD}{'ID':<4} {'Status':<10} {'Task Description'}{Colors.ENDC}")
    print("-" * 40)
    for i, task in enumerate(tasks, 1):
        status = f"{Colors.OKGREEN}[DONE]{Colors.ENDC}" if task['done'] else f"{Colors.FAIL}[PENDING]{Colors.ENDC}"
        print(f"{i:<4} {status:<18} {task['title']}")

def add_task(tasks):
    title = input(f"\n{Colors.BOLD}Enter task description: {Colors.ENDC}").strip()
    if title:
        tasks.append({"title": title, "done": False})
        save_tasks(tasks)
        print(f"{Colors.OKGREEN}Task added successfully!{Colors.ENDC}")
    else:
        print(f"{Colors.FAIL}Task description cannot be empty.{Colors.ENDC}")

def update_task(tasks):
    list_tasks(tasks)
    if not tasks: return
    
    try:
        idx = int(input(f"\n{Colors.BOLD}Enter task ID to toggle status (0 to cancel): {Colors.ENDC}")) - 1
        if idx == -1: return
        if 0 <= idx < len(tasks):
            tasks[idx]['done'] = not tasks[idx]['done']
            save_tasks(tasks)
            print(f"{Colors.OKGREEN}Task status updated!{Colors.ENDC}")
        else:
            print(f"{Colors.FAIL}Invalid ID.{Colors.ENDC}")
    except ValueError:
        print(f"{Colors.FAIL}Please enter a valid number.{Colors.ENDC}")

def delete_task(tasks):
    list_tasks(tasks)
    if not tasks: return
    
    try:
        idx = int(input(f"\n{Colors.BOLD}Enter task ID to delete (0 to cancel): {Colors.ENDC}")) - 1
        if idx == -1: return
        if 0 <= idx < len(tasks):
            removed = tasks.pop(idx)
            save_tasks(tasks)
            print(f"{Colors.OKGREEN}Deleted: {removed['title']}{Colors.ENDC}")
        else:
            print(f"{Colors.FAIL}Invalid ID.{Colors.ENDC}")
    except ValueError:
        print(f"{Colors.FAIL}Please enter a valid number.{Colors.ENDC}")

def main():
    tasks = load_tasks()
    while True:
        show_menu()
        choice = input(f"{Colors.BOLD}Select an option (1-5): {Colors.ENDC}").strip()
        
        if choice == '1':
            list_tasks(tasks)
        elif choice == '2':
            add_task(tasks)
        elif choice == '3':
            update_task(tasks)
        elif choice == '4':
            delete_task(tasks)
        elif choice == '5':
            print(f"\n{Colors.OKBLUE}Goodbye! Stay productive!{Colors.ENDC}")
            break
        else:
            print(f"{Colors.FAIL}Invalid choice. Try again.{Colors.ENDC}")

if __name__ == "__main__":
    main()
