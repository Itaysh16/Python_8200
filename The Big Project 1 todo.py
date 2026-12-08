#This is a simple task manager application that allows users to add, display, mark as completed, and delete tasks. The tasks are saved in a JSON file for persistence across sessions.
import json
#The Task class represents a single task with attributes for title, priority, due date, and completion status.
class Task():
    def __init__(self, title, priority, due_date):
        """Initializes a new Task instance with the given title, priority, and due date. The task is initially marked as not completed."""
        self.title = title
        self.priority = priority
        self.due_date = due_date
        self.completed = False

    def __str__(self):
        """Returns a string representation of the task, including its title, priority, due date, and completion status."""
        return f"Title: {self.title}, Priority: {self.priority}, Due Date: {self.due_date}, Completed: {self.completed}"

    def __eq__(self, other):
        """Checks if two Task instances are equal based on their title, priority, and due date."""
        return self.title == other.title and self.priority == other.priority and self.due_date == other.due_date

#The TaskManager class manages a collection of tasks, allowing users to add, display, mark as completed, and delete tasks. It also handles saving and loading tasks from a JSON file for persistence.
class TaskManager():
    def __init__(self):
        """Initializes a new TaskManager instance and loads tasks from the JSON file."""
        self.tasks= []
        self.load_tasks()

    def add_task(self, title, priority, due_date):
        """Adds a new task to the task list with the given title, priority, and due date."""
        self.tasks.append(Task(title, priority, due_date)) 

    def save_tasks(self):
        """Saves the current list of tasks to a JSON file."""
        dictionaries_list = []
        for task in self.tasks:
            task_dict = {
                "title": task.title,
                "priority": task.priority,
                "due_date": task.due_date,
                "completed": task.completed
            }
            dictionaries_list.append(task_dict)
        
        with open("task.json", "w", encoding="utf-8") as f:
            json.dump(dictionaries_list, f, ensure_ascii=False, indent=4)

    def load_tasks(self):
        """Loads tasks from the JSON file into the task list. If the file does not exist or is empty, it initializes an empty task list."""
        self.tasks = []
        try:
            with open("task.json", "r", encoding="utf-8") as f:
                dictionaries_list = json.load(f)
                for task_dict in dictionaries_list:
                    new_task = Task(
                        task_dict["title"], 
                        task_dict["priority"], 
                        task_dict["due_date"]
                    )
                    if "completed" in task_dict:
                        new_task.completed = task_dict["completed"]
                        
                    self.tasks.append(new_task)
        except (FileNotFoundError, json.JSONDecodeError):
            pass

    def display_tasks(self):
        """Displays all tasks in the task list. If there are no tasks, it informs the user."""
        if not self.tasks:
            print("There are no tasks in the binder right now.")
            return None
        for task in self.tasks:
            print(task)

    def mark_completed(self, task_index):
        """Marks a task as completed based on its index in the task list. If the index is invalid, it informs the user."""
        if 0 <= task_index < len(self.tasks):
            self.tasks[task_index].completed = True
            self.save_tasks()  # שומר מיד את השינוי לקובץ ה-JSON!
            print(f"Task '{self.tasks[task_index].title}' marked as completed! ✓")
        else:
            print("Error: Invalid task index.")

    def delete_task(self, task_index):
        """Deletes a task from the task list based on its index. If the index is invalid, it informs the user."""
        if 0 <= task_index < len(self.tasks):
            removed_task = self.tasks.pop(task_index)
            self.save_tasks()
            print(f"Task '{removed_task.title}' deleted successfully!")
        else:
            print("Error: Invalid task index.")

#Main block to run the Task Manager application. It provides a menu-driven interface for users to interact with the task manager, allowing them to display tasks, add new tasks, mark tasks as completed, delete tasks, or exit the application.
if __name__ == "__main__":
    print("=== Starting Task Manager App ===")
    
    # יוצרים מופע של הקלסר (טוען אוטומטית משימות קיימות מהקובץ)
    manager = TaskManager()
    # לולאה אינסופית להצגת תפריט למשתמש עד שהוא בוחר לצאת
    while True:
        print("\n==============================")
        print("       TASK MANAGER MENU      ")
        print("==============================")
        print("1. Display all tasks")
        print("2. Add a new task")
        print("3. Mark task as completed")
        print("4. Delete a task")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")
        # בודקים את הבחירה של המשתמש ומבצעים את הפעולה המתאימה
        if choice == "1":
            """Displays all current tasks in the task manager. If there are no tasks, it informs the user."""
            print("\n--- Current Tasks ---")
            manager.display_tasks()
            
        elif choice == "2":
            """Prompts the user to add a new task by entering the title, priority, and due date. The new task is then added to the task manager."""
            print("\n--- Add New Task ---")
            title = input("Enter task title: ")
            priority = input("Enter priority (High/Medium/Low): ")
            due_date = input("Enter due date (YYYY-MM-DD): ")
            manager.add_task(title, priority, due_date)
            print("Task added successfully!")
            
        elif choice == "3":
            """Prompts the user to mark a task as completed by entering its index. The task is then marked as completed."""
            print("\n--- Mark Task as Completed ---")
            manager.display_tasks()
            if manager.tasks:
                try:
                    # מקבלים מהמשתמש את המספר הסידורי (ממירים ל-int)
                    task_index = int(input("Enter the task number to complete: "))
                    manager.mark_completed(task_index)
                except ValueError:
                    print("Error: Please enter a valid number.")

        elif choice == "4":
            """Prompts the user to delete a task by entering its index. The task is then removed from the task manager."""
            print("\n--- Delete a Task ---")
            manager.display_tasks()
            if manager.tasks:
                try:
                    task_index = int(input("Enter the task number to delete: "))
                    manager.delete_task(task_index)
                except ValueError:
                    print("Error: Please enter a valid number.")
            
        elif choice == "5":
            """Exits the task manager application. It saves any changes to the tasks and informs the user that the application is closing."""
            print("\nExiting Task Manager. Goodbye!")
            manager.save_tasks()
            break  # שובר את הלולאה ומסיים את התוכנית
            
        else:
            print("\nInvalid choice! Please choose a number between 1 and 5.")



