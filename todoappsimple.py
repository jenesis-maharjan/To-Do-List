# -------------------
# Task Class
# -------------------
class Task:
    """Represents a single task in the To-Do app"""
    
    def __init__(self, title):
        # Each Task object has its own title and completed status
        self.title = title
        self.completed = False  # Initially not done

    def mark_done(self):
        # Marks this task as completed
        self.completed = True

    def edit_task(self, new_title):
        # Updates the task's title
        self.title = new_title

    def __str__(self):
        # Returns readable string when printing a task
        status = "✔️ Done" if self.completed else "❌ Pending"
        return f"{self.title} [{status}]"


# -------------------
# ToDoList Class
# -------------------
class ToDoList:
    """Manages multiple Task objects"""
    
    def __init__(self):
        self.tasks = []  # Stores all Task objects

    def add_task(self, title):
        """Add a new task"""
        task = Task(title)       # Create Task object
        self.tasks.append(task)  # Add to list
        print(f"Task '{title}' added successfully!")

    def show_tasks(self):
        """Show all tasks with numbers"""
        if not self.tasks:
            print("No tasks found!")
            return
        print("\n--- Your Tasks ---")
        for idx, task in enumerate(self.tasks, start=1):
            print(f"{idx}. {task}")  # Calls Task.__str__()

    def mark_task_done(self, task_number):
        """Mark a task as done by number"""
        if 0 < task_number <= len(self.tasks):
            self.tasks[task_number-1].mark_done()  # Access specific Task
            print(f"Task {task_number} marked as done!")
        else:
            print("Invalid task number!")

    def edit_task(self, task_number, new_title):
        """Edit a task's title by number"""
        if 0 < task_number <= len(self.tasks):
            self.tasks[task_number-1].edit_task(new_title)  # Call Task method
            print(f"Task {task_number} updated!")
        else:
            print("Invalid task number!")

    def delete_task(self, task_number):
        """Delete a task by number"""
        if 0 < task_number <= len(self.tasks):
            removed_task = self.tasks.pop(task_number-1)  # Remove from list
            print(f"Task '{removed_task.title}' deleted!")
        else:
            print("Invalid task number!")


# -------------------
# Menu-driven Loop
# -------------------
todo = ToDoList()  # Create one ToDoList object

while True:  # Loop until user chooses to exit
    print("\n--- To-Do App Menu ---")
    print("1. Add Task")
    print("2. Show Tasks")
    print("3. Mark Task as Done")
    print("4. Edit Task")
    print("5. Delete Task")
    print("6. Exit")

    # Input validation
    try:
        choice = int(input("Enter your choice (1-6): "))
    except ValueError:
        print("Please enter a number from 1-6!")
        continue

    # Pattern matching (like switch-case in Java)
    match choice:
        case 1:
            title = input("Enter task title: ")
            todo.add_task(title)
        case 2:
            todo.show_tasks()
        case 3:
            task_num = int(input("Enter task number to mark done: "))
            todo.mark_task_done(task_num)
        case 4:
            task_num = int(input("Enter task number to edit: "))
            new_title = input("Enter new title: ")
            todo.edit_task(task_num, new_title)
        case 5:
            task_num = int(input("Enter task number to delete: "))
            todo.delete_task(task_num)
        case 6:
            print("Goodbye! Have a productive day!")
            break
        case _:
            print("Invalid choice! Please enter 1-6.")