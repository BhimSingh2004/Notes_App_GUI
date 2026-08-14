import tkinter as tk
from tkinter import ttk, messagebox, font
import json
from tkinter.ttk import Style
import ttkbootstrap as tb
# from ttkbootstrap import style
# from ttkbootstrap.style import theme

# main window
root = tk.Tk()
root.title("Notes App")
root.geometry("500x500")
# style = Style(theme="journal")
# style = ttk.Window(themename="journal")
style = ttk.Style()

# configure the tab font to be bold
style.configure("TNotebook.Tab",font=("TkDefaultFont",14,"bold"))

# create the notebook to hold the notes
notebook = ttk.Notebook(root,style="TNotebook")

# Load saved Notes
notes = {}
try:
    with open("notes.json", "r") as f:
        notes = json.load(f)
except FileNotFoundError:
    pass

# create the notebook to hold the notes
notebook = ttk.Notebook(root)
notebook.pack(padx=10, pady=10, fill=tk.BOTH, expand= True)

# create a function to add a new note
def add_note():
    # create a new tab for the note
    note_frame = ttk.Frame(notebook,padding=10)
    notebook.add(note_frame, text="New Note")

#     Create entry widgets for the title and content of the note
    title_label = ttk.Label(note_frame, text="Title:")
    title_label.grid(row=0, column=0, padx=10, pady=10, sticky="w")

    title_entry = ttk.Entry(note_frame, width=40)
    title_entry.grid(row=0, column=1, padx=10, pady=10)

    content_label = ttk.Label(note_frame, text="Content:")
    content_label.grid(row=1, column=0, padx=10,pady=10, sticky="w")

    # content_entry = ttk.Entry(note_frame, width=40)
    content_entry = tk.Text(note_frame, width=40, height=10)
    content_entry.grid(row=1, column=1, padx=10, pady=10)

#     Create a function to save the note
    def save_note():
#         Get the title and content of the note
        title = title_entry.get()
        content = content_entry.get("1.0",tk.END)

#         Add the note to the note dictionary
        notes[title] = content.strip()

#         Save the note dictionary to the file
        with open("notes.json", "w") as f:
            json.dump(notes,f)

#         Add the note to the notebook
        note_content = tk.Text(notebook, width=40, height=10)
        note_content.insert(tk.END, content)
        notebook.forget(notebook.select())
        notebook.add(note_content, text=title)


#       Add a save button to the note frame

    save_button = ttk.Button(note_frame, text="Save", command=save_note, style="secondary.TButton")
    save_button.grid(row=2, column=1, padx=10, pady=10)

def load_notes():
    try:
        with open("notes.json", "r")as f:
            notes = json.load(f)

        for title, content in notes.items():
#             Add note to the notebook
            note_content = tk.Text(notebook, width=40, height=10)
            note_content.insert(tk.END, content)
            notebook.add(note_content, text=title)
    except FileNotFoundError:
#         If the file doesn't exist, do nothing
        pass

#       Call the load_notes function when the app starts
load_notes()

# Create a function to delete a note
def delete_note():

    # Check if there is any tab
    if not notebook.tabs():
        messagebox.showinfo("Delete Note", "There are no notes to delete.")
        return

    # Get currently selected tab
    current_tab = notebook.select()

    # Get note title
    note_title = notebook.tab(current_tab, "text")

    # Confirmation
    confirm = messagebox.askyesno(
        "Delete Note",
        f"Are you sure you want to delete '{note_title}'?"
    )

    if confirm:

        # Remove tab
        notebook.forget(current_tab)

        # Remove note from dictionary if it exists
        if note_title in notes:
            notes.pop(note_title)

            # Save updated notes
            with open("notes.json", "w") as f:
                json.dump(notes, f)

# Add buttons to the main window
new_button = ttk.Button(root, text="New Note",
                        command=add_note, style="info.TButton")
new_button.pack(side=tk.LEFT, padx=10, pady=10)

delete_button = ttk.Button(root, text="Delete",
                           command=delete_note, style="primary.TButton")
delete_button.pack(side=tk.LEFT, padx=10, pady=10)

root.mainloop()




