import tkinter as tk
from tkinter import messagebox

# Add Task
def add_task():
    task = task_entry.get()

    if task != "":
        task_listbox.insert(tk.END, task)
        task_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Please enter a task!")

# Delete Task
def delete_task():
    try:
        selected = task_listbox.curselection()
        task_listbox.delete(selected)
    except:
        messagebox.showwarning("Warning", "Select a task first!")

# Clear All Tasks
def clear_tasks():
    task_listbox.delete(0, tk.END)

# Main Window
root = tk.Tk()
root.title("To-Do List Application")
root.geometry("450x550")
root.config(bg="#EAF6F6")

# Title
title = tk.Label(
    root,
    text="My To-Do List",
    font=("Arial", 20, "bold"),
    bg="#EAF6F6"
)
title.pack(pady=15)

# Entry Box
task_entry = tk.Entry(
    root,
    width=30,
    font=("Arial", 14)
)
task_entry.pack(pady=10)

# Add Button
add_btn = tk.Button(
    root,
    text="Add Task",
    bg="lightgreen",
    width=15,
    command=add_task
)
add_btn.pack(pady=5)

# Listbox
task_listbox = tk.Listbox(
    root,
    width=40,
    height=15,
    font=("Arial", 12)
)
task_listbox.pack(pady=15)

# Delete Button
delete_btn = tk.Button(
    root,
    text="Delete Task",
    bg="tomato",
    width=15,
    command=delete_task
)
delete_btn.pack(pady=5)

# Clear Button
clear_btn = tk.Button(
    root,
    text="Clear All",
    bg="orange",
    width=15,
    command=clear_tasks
)
clear_btn.pack(pady=5)

root.mainloop()