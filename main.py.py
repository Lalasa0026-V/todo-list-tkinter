from tkinter import ttk
import customtkinter as ctk
from tkinter import *
from tkinter import messagebox
root = Tk()
root.configure(bg="#f0f4f8")
root.title("To-Do List")
root.geometry("600x500")
tasks = []
def save_t():
    with open("tasks.txt", "w", encoding="utf-8") as f:
        for task, deadline in tasks:
            f.write(f"{task}|{deadline}\n")
def insert_t():
    tasks.clear()
    try:
        with open("tasks.txt", "r", encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split("|")
                task = parts[0]
                deadline = parts[1]
                tasks.append([task, deadline])
    except FileNotFoundError:
        pass
    refresh_listbox()
def refresh_listbox():
    task_listbox.delete(0, END)
    for i, (task, deadline) in enumerate(tasks, start=1):
        if task.startswith("[X] "):
            clean_task = task.replace("[X] ", "")
            checkmark = "\u2713"
        else:
            clean_task = task
            checkmark = ""
        task_listbox.insert(END,f"{i}. {clean_task:<20} | Due: {deadline:<10} {checkmark}")
def add_t():
    task = task_entry.get().strip()
    deadline = deadline_entry.get().strip()
    if task == "":
        messagebox.showwarning("Warning","Please enter a task")
        return
    tasks.append([task, deadline])
    save_t()
    refresh_listbox()
    task_entry.delete(0, END)
    deadline_entry.delete(0, END)
def mark_completed():
    try:
        selected = task_listbox.curselection()[0]
        task, deadline = tasks[selected]
        if not task.startswith("[X] "):
            tasks[selected][0] = "[X] " + task
        save_t()
        refresh_listbox()
    except IndexError:
        messagebox.showwarning("Warning","Select a task first")
def delete_task():
    try:
        selected = task_listbox.curselection()[0]
        tasks.pop(selected)
        save_t()
        refresh_listbox()
    except IndexError:
        messagebox.showwarning("Warning","Select a task first")
def clear_t():
    answer = messagebox.askyesno("Confirmation","Do you want to delete all tasks")
    if answer:
        task_listbox.delete(0, END)
        tasks.clear()
        save_t()
title_frame = Frame(root,bg="#f0f4f8")
title_frame.pack(pady=10)
input_frame=Frame(root, bg = "white",bd=2,relief="groove")
input_frame.pack(pady=10,padx=20,fill="x")
list_frame=Frame(root,bg="white",bd=2,relief="groove")
list_frame.pack(pady=10,padx=20,fill="both",expand=True)
root.bind("<Return>",lambda event: add_t())
Label(title_frame,text="TO-DO LIST",font=("Arial", 20, "bold"),bg = "#f0f4f8",fg="#2c3e50").pack(pady=10)
Label(input_frame,text="Task",font = ("Arial",12,"bold")).pack()
task_entry = Entry(input_frame,width=30, font=("Arial", 12))
task_entry.pack(pady=5)
Label(input_frame,text="Deadline",font = ("Arial",12,"bold")).pack()
deadline_entry = Entry(input_frame,width=30, font=("Arial", 12))
deadline_entry.pack(pady=5)
Button(input_frame,text="Add Task",fg="purple",bg="#f0f4f8",command=add_t,width=20).pack(pady=5)
task_listbox = Listbox(list_frame,width=70,height=15,font=("Consolas", 11))
task_listbox.pack(pady=10)
scrollbar = Scrollbar(root)
scrollbar.pack(side=RIGHT, fill=Y)
task_listbox.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=task_listbox.yview)
Button(root,text="Mark Completed",fg = "green",bg = "#f0f4f8",command=mark_completed,width=20).pack(pady=5)
Button(root,text="Delete Task",fg = "red",bg = "#f0f4f8",command=delete_task,width=20).pack(pady=5)
Button(root,text="Clear tasks",font = "#2c3e50",command=clear_t,width=20).pack(pady=10)
insert_t()
root.mainloop()