"""Simple CLI task manager."""

import json
import os
import sys
from datetime import datetime

DATA_FILE = "tasks.json"
VERSION = "1.0.0"


def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE) as f:
        return json.load(f)


def save_tasks(tasks):
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def add_task(title):
    tasks = load_tasks()
    task = {
        "id": len(tasks) + 1,
        "title": title,
        "done": False,
        "created_at": datetime.now().isoformat(),
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"Added task #{task['id']}: {title}")


def list_tasks(show_all=False):
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
        return

    for task in tasks:
        if not show_all and task["done"]:
            continue
        status = "[x]" if task["done"] else "[ ]"
        print(f"{status} #{task['id']} {task['title']}")


def complete_task(task_id):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            task["completed_at"] = datetime.now().isoformat()
            save_tasks(tasks)
            print(f"Marked task #{task_id} as done.")
            return
    print(f"Task #{task_id} not found.")


def delete_task(task_id):
    tasks = load_tasks()
    original_len = len(tasks)
    tasks = [t for t in tasks if t["id"] != task_id]
    if len(tasks) == original_len:
        print(f"Task #{task_id} not found.")
        return
    save_tasks(tasks)
    print(f"Deleted task #{task_id}.")


def print_help():
    print(
        """Usage:
  python todo_app.py add <title>       Add a new task
  python todo_app.py list              List pending tasks
  python todo_app.py list --all        List all tasks (including done)
  python todo_app.py done <id>         Mark a task as complete
  python todo_app.py delete <id>       Delete a task
  python todo_app.py --version         Show version
"""
    )


def main():
    if len(sys.argv) < 2:
        print_help()
        return

    cmd = sys.argv[1]

    if cmd == "--version":
        print(f"todo_app {VERSION}")
        return

    if cmd == "add":
        if len(sys.argv) < 3:
            print("Usage: todo_app.py add <title>")
            return
        add_task(" ".join(sys.argv[2:]))

    elif cmd == "list":
        show_all = "--all" in sys.argv
        list_tasks(show_all=show_all)

    elif cmd == "done":
        if len(sys.argv) < 3:
            print("Usage: todo_app.py done <id>")
            return
        complete_task(int(sys.argv[2]))

    elif cmd == "delete":
        if len(sys.argv) < 3:
            print("Usage: todo_app.py delete <id>")
            return
        delete_task(int(sys.argv[2]))

    else:
        print_help()


if __name__ == "__main__":
    main()
