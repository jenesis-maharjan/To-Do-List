import tkinter as tk
from tkinter import ttk, messagebox  # For popup warnings and alerts

# -------------------
# Task Class
# -------------------
class Task:
    """Represents a single task in the To-Do app"""
    def __init__(self, title):
        # Constructor: sets title and completion status
        self.title = title
        self.completed = False  # Initially task is not done

    def mark_done(self):
        """Marks the task as completed"""
        self.completed = True

    def edit_task(self, new_title):
        """Edits the task title"""
        self.title = new_title

    def __str__(self):
        """String representation of the task for display"""
        status = "✓ Done" if self.completed else "○ Pending"
        return f"{self.title} [{status}]"

# -------------------
# ToDoList Class
# -------------------
class ToDoList:
    """Manages multiple Task objects"""
    def __init__(self):
        self.tasks = []  # List to store Task objects

    def add_task(self, title):
        """Add a new task"""
        if title.strip() == "":  # Ignore empty titles
            return False
        task = Task(title)       # Create a new Task object
        self.tasks.append(task)  # Add it to the list
        return True

    def delete_task(self, index):
        """Delete a task by index"""
        if 0 <= index < len(self.tasks):
            self.tasks.pop(index)  # Remove Task from list
            return True
        return False

    def mark_task_done(self, index):
        """Mark a task as completed by index"""
        if 0 <= index < len(self.tasks):
            self.tasks[index].mark_done()  # Call Task method
            return True
        return False

    def edit_task(self, index, new_title):
        """Edit a task's title by index"""
        if 0 <= index < len(self.tasks) and new_title.strip() != "":
            self.tasks[index].edit_task(new_title)  # Call Task method
            return True
        return False

# -------------------
# Tkinter GUI Application
# -------------------
class ToDoApp:
    """GUI App for managing To-Do List using Tkinter"""
    def __init__(self, root):
        self.root = root
        self.root.title("TaskMaster Pro")
        self.root.geometry("600x500")
        self.root.configure(bg='#1e1e1e')  # Dark background
        self.root.resizable(True, True)
        
        # Center the window
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
        
        # Set ttk style
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('TButton', font=('Segoe UI', 10, 'bold'), padding=8, relief='flat', background='#0078d4', foreground='white')
        style.map('TButton', background=[('active', '#106ebe')])
        style.configure('TEntry', font=('Segoe UI', 10), padding=5, fieldbackground='#3c3c3c', foreground='white', insertcolor='white')
        style.configure('TLabel', font=('Segoe UI', 12, 'bold'), background='#1e1e1e', foreground='white')
        style.configure('TFrame', background='#1e1e1e')
        
        self.todo_list = ToDoList()

        # Title label
        title_label = ttk.Label(root, text="TaskMaster Pro", foreground='#00cc44', font=('Segoe UI', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=2, pady=15)

        # Progress label and bar
        self.progress_label = ttk.Label(root, text="Progress: 0% (0/0 tasks)")
        self.progress_label.grid(row=1, column=0, columnspan=2, pady=5)
        
        self.progress_bar = ttk.Progressbar(root, orient='horizontal', mode='determinate', length=400, style='TProgressbar')
        self.progress_bar.grid(row=2, column=0, columnspan=2, pady=10)
        style.configure('TProgressbar', background='#00cc44', troughcolor='#3c3c3c', borderwidth=0, lightcolor='#00cc44', darkcolor='#00cc44')

        # --- GUI Widgets ---
        # Frame for input
        input_frame = ttk.Frame(root, padding=10)
        input_frame.grid(row=3, column=0, columnspan=2, sticky='ew')
        
        # Entry widget for typing new task
        self.entry = ttk.Entry(input_frame, width=50)
        self.entry.grid(row=0, column=0, padx=5, pady=5, sticky='ew')
        self.entry.bind('<Return>', lambda event: self.add_task())  # Bind Enter key to add task

        # Button to add task
        self.add_btn = ttk.Button(input_frame, text="Add Task", command=self.add_task)
        self.add_btn.grid(row=0, column=1, padx=5)

        # Frame for listbox
        list_frame = ttk.Frame(root, padding=10)
        list_frame.grid(row=4, column=0, columnspan=2, sticky='nsew')
        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(0, weight=1)
        
        # Listbox to display all tasks with scrollbar
        self.listbox = tk.Listbox(list_frame, height=15, font=('Segoe UI', 10), bg='#3c3c3c', fg='white', selectbackground='#0078d4', selectforeground='white', relief='flat', borderwidth=0, highlightthickness=0)
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.listbox.yview)
        self.listbox.configure(yscrollcommand=scrollbar.set)
        self.listbox.grid(row=0, column=0, sticky='nsew')
        scrollbar.grid(row=0, column=1, sticky='ns')

        # Frame for buttons
        button_frame = ttk.Frame(root, padding=10)
        button_frame.grid(row=5, column=0, columnspan=2, sticky='ew')
        
        # Button to mark selected task as done
        self.done_btn = ttk.Button(button_frame, text="Mark Done", command=self.mark_done)
        self.done_btn.grid(row=0, column=0, padx=5, pady=5)

        # Button to delete selected task
        self.delete_btn = ttk.Button(button_frame, text="Delete", command=self.delete_task)
        self.delete_btn.grid(row=0, column=1, padx=5, pady=5)

        # Button to edit selected task
        self.edit_btn = ttk.Button(button_frame, text="Edit", command=self.edit_task)
        self.edit_btn.grid(row=0, column=2, padx=5, pady=5)

        # Configure grid weights
        root.columnconfigure(0, weight=1)
        root.columnconfigure(1, weight=1)
        root.rowconfigure(4, weight=1)

    # -------------------
    # GUI Methods
    # -------------------
    def add_task(self):
        """Add a new task from the entry widget"""
        title = self.entry.get()  # Get text from entry
        if self.todo_list.add_task(title):  # Call ToDoList method
            self.update_listbox()           # Refresh the listbox
            self.entry.delete(0, tk.END)   # Clear entry after adding
        else:
            messagebox.showwarning("Input Error", "Please enter a valid task.")

    def delete_task(self):
        """Delete the selected task from listbox"""
        try:
            index = self.listbox.curselection()[0]  # Get selected index
            self.todo_list.delete_task(index)       # Delete task
            self.update_listbox()                   # Refresh listbox
        except IndexError:
            messagebox.showwarning("Selection Error", "Please select a task to delete.")

    def mark_done(self):
        """Mark the selected task as done"""
        try:
            index = self.listbox.curselection()[0]  # Get selected index
            self.todo_list.mark_task_done(index)    # Mark done
            self.update_listbox()                   # Refresh listbox
        except IndexError:
            messagebox.showwarning("Selection Error", "Please select a task to mark done.")

    def edit_task(self):
        """Edit the selected task with new title from entry"""
        try:
            index = self.listbox.curselection()[0]  # Get selected index
            new_title = self.entry.get()            # Get new title
            if self.todo_list.edit_task(index, new_title):  # Update task
                self.update_listbox()               # Refresh listbox
                self.entry.delete(0, tk.END)       # Clear entry
            else:
                messagebox.showwarning("Input Error", "Please enter a valid new title.")
        except IndexError:
            messagebox.showwarning("Selection Error", "Please select a task to edit.")

    def update_listbox(self):
        """Refresh the listbox to display current tasks"""
        self.listbox.delete(0, tk.END)             # Clear all items
        for task in self.todo_list.tasks:
            self.listbox.insert(tk.END, str(task)) # Insert updated tasks
        self.update_progress()

    def update_progress(self):
        """Update the progress bar and label"""
        total = len(self.todo_list.tasks)
        done = sum(1 for task in self.todo_list.tasks if task.completed)
        if total > 0:
            percent = int((done / total) * 100)
        else:
            percent = 0
        self.progress_bar['value'] = percent
        self.progress_label.config(text=f"Progress: {percent}% ({done}/{total} tasks)")

# -------------------
# Run the app
# -------------------
if __name__ == "__main__":
    root = tk.Tk()      # Create main window
    app = ToDoApp(root) # Create app object
    root.mainloop()     # Run Tkinter event loop