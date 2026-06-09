import json
import os
from dataclasses import asdict, dataclass
from typing import List

DATA_FILE = "todo_data.json"


@dataclass
class Task:
    description: str
    done: bool = False


class ToDoList:
    def __init__(self, storage_path: str = DATA_FILE):
        self.storage_path = storage_path
        self.tasks: List[Task] = []
        self.load_tasks()

    def load_tasks(self):
        if os.path.exists(self.storage_path):
            try:
                with open(self.storage_path, "r", encoding="utf-8") as file:
                    data = json.load(file)
                    self.tasks = [Task(**item) for item in data]
            except (json.JSONDecodeError, IOError):
                print("Warning: Could not load tasks, starting with an empty list.")
                self.tasks = []
        else:
            self.tasks = []

    def save_tasks(self):
        try:
            with open(self.storage_path, "w", encoding="utf-8") as file:
                json.dump([asdict(task) for task in self.tasks], file, indent=2)
        except IOError:
            print("Error: Could not save tasks.")

    def add_task(self, description: str):
        description = description.strip()
        if not description:
            print("Task description cannot be empty.")
            return
        self.tasks.append(Task(description=description))
        self.save_tasks()
        print(f"Task added: '{description}'")

    def view_tasks(self, filter_done: bool | None = None):
        if not self.tasks:
            print("No tasks in the list.")
            return

        if filter_done is True:
            visible_tasks = [task for task in self.tasks if task.done]
        elif filter_done is False:
            visible_tasks = [task for task in self.tasks if not task.done]
        else:
            visible_tasks = self.tasks

        if not visible_tasks:
            print("No tasks match the selected filter.")
            return

        print("\nTo-Do List:")
        for index, task in enumerate(visible_tasks, start=1):
            status = "Done" if task.done else "Pending"
            print(f"{index}. {task.description} [{status}]")

    def update_task(self, task_number: int, new_description: str):
        if 1 <= task_number <= len(self.tasks):
            new_description = new_description.strip()
            if not new_description:
                print("New description cannot be empty.")
                return
            self.tasks[task_number - 1].description = new_description
            self.save_tasks()
            print(f"Task {task_number} updated.")
        else:
            print("Invalid task number.")

    def toggle_task_status(self, task_number: int, done: bool):
        if 1 <= task_number <= len(self.tasks):
            self.tasks[task_number - 1].done = done
            self.save_tasks()
            status_text = "done" if done else "pending"
            print(f"Task {task_number} marked as {status_text}.")
        else:
            print("Invalid task number.")

    def delete_task(self, task_number: int):
        if 1 <= task_number <= len(self.tasks):
            removed = self.tasks.pop(task_number - 1)
            self.save_tasks()
            print(f"Task deleted: '{removed.description}'")
        else:
            print("Invalid task number.")


def read_int(prompt: str) -> int | None:
    try:
        return int(input(prompt))
    except ValueError:
        print("Please enter a valid number.")
        return None


def main():
    todo = ToDoList()

    while True:
        print("\nTo-Do List Menu:")
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. View Pending Tasks")
        print("4. View Completed Tasks")
        print("5. Update Task")
        print("6. Mark Task as Done")
        print("7. Mark Task as Pending")
        print("8. Delete Task")
        print("9. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            description = input("Enter task description: ").strip()
            todo.add_task(description)
        elif choice == "2":
            todo.view_tasks()
        elif choice == "3":
            todo.view_tasks(filter_done=False)
        elif choice == "4":
            todo.view_tasks(filter_done=True)
        elif choice == "5":
            index = read_int("Enter task number to update: ")
            if index is not None:
                new_description = input("Enter the new description: ").strip()
                todo.update_task(index, new_description)
        elif choice == "6":
            index = read_int("Enter task number to mark done: ")
            if index is not None:
                todo.toggle_task_status(index, True)
        elif choice == "7":
            index = read_int("Enter task number to mark pending: ")
            if index is not None:
                todo.toggle_task_status(index, False)
        elif choice == "8":
            index = read_int("Enter task number to delete: ")
            if index is not None:
                todo.delete_task(index)
        elif choice == "9":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select a number from 1 to 9.")


if __name__ == "__main__":
    main()