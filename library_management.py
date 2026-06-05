import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from datetime import datetime
import json
import os

# ==========================================
# DATABASE
# ==========================================
DATA_FILE = "books.json"
library = {}

# ==========================================
# SAVE DATA
# ==========================================
def save_data():
    with open(DATA_FILE, "w") as file:
        json.dump(library, file, indent=4)

# ==========================================
# LOAD DATA
# ==========================================
def load_data():
    global library

    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            library = json.load(file)

# ==========================================
# AUTO BOOK ID
# ==========================================
def generate_book_id():

    if len(library) == 0:
        return "B001"

    numbers = []

    for book_id in library.keys():
        numbers.append(int(book_id[1:]))

    next_id = max(numbers) + 1

    return f"B{next_id:03d}"

# ==========================================
# UPDATE STATISTICS
# ==========================================
def update_statistics():

    total_books = len(library)

    borrowed_books = sum(
        1
        for book in library.values()
        if book["borrowed"]
    )

    available_books = total_books - borrowed_books

    total_label.config(
        text=f"📚 Total Books: {total_books}"
    )

    borrowed_label.config(
        text=f"📕 Borrowed: {borrowed_books}"
    )

    available_label.config(
        text=f"📗 Available: {available_books}"
    )

# ==========================================
# REFRESH TABLE
# ==========================================
def refresh_table(data=None):

    tree.delete(*tree.get_children())

    source = data if data else library

    for book_id, info in source.items():

        status = (
            "Borrowed"
            if info["borrowed"]
            else "Available"
        )

        tree.insert(
            "",
            tk.END,
            values=(
                book_id,
                info["title"],
                info["borrower"],
                info["student_id"],
                status,
                info["register_date"],
                info["borrow_date"],
                info["return_date"]
            )
        )

    update_statistics()

# ==========================================
# REGISTER BOOK WINDOW
# ==========================================
def register_book():

    register_window = tk.Toplevel(root)

    register_window.title(
        "Register Book"
    )

    register_window.geometry(
        "400x250"
    )

    register_window.configure(
        bg="#34495E"
    )

    tk.Label(
        register_window,
        text="Book Title",
        bg="#34495E",
        fg="white"
    ).pack(pady=10)

    title_entry = tk.Entry(
        register_window,
        width=35
    )

    title_entry.pack()

    def submit():

        title = (
            title_entry.get()
            .strip()
        )

        if title == "":

            messagebox.showwarning(
                "Warning",
                "Enter Book Title"
            )

            return

        book_id = generate_book_id()

        library[book_id] = {

            "title": title,

            "borrowed": False,

            "borrower": "",

            "student_id": "",

            "register_date":
                datetime.now().strftime(
                    "%d/%m/%Y"
                ),

            "borrow_date": "",

            "return_date": ""
        }

        save_data()

        refresh_table()

        messagebox.showinfo(
            "Success",
            f"""
Book Registered

Book ID:
{book_id}
            """
        )

        register_window.destroy()

    tk.Button(
        register_window,
        text="Register Book",
        bg="#27AE60",
        fg="white",
        width=20,
        command=submit
    ).pack(pady=20)


# ==========================================
# BORROW BOOK WINDOW
# ==========================================
def borrow_book():

    borrow_window = tk.Toplevel(root)

    borrow_window.title(
        "Borrow Book"
    )

    borrow_window.geometry(
        "450x450"
    )

    borrow_window.configure(
        bg="#34495E"
    )

    tk.Label(
        borrow_window,
        text="Book ID",
        bg="#34495E",
        fg="white"
    ).pack(pady=5)

    book_id_entry = tk.Entry(
        borrow_window,
        width=30
    )

    book_id_entry.pack()

    tk.Label(
        borrow_window,
        text="Borrower Name",
        bg="#34495E",
        fg="white"
    ).pack(pady=5)

    borrower_entry = tk.Entry(
        borrow_window,
        width=30
    )

    borrower_entry.pack()

    tk.Label(
        borrow_window,
        text="Student ID",
        bg="#34495E",
        fg="white"
    ).pack(pady=5)

    student_entry = tk.Entry(
        borrow_window,
        width=30
    )

    student_entry.pack()

    tk.Label(
        borrow_window,
        text="Due Date",
        bg="#34495E",
        fg="white"
    ).pack(pady=5)

    due_date = DateEntry(
        borrow_window,
        width=20,
        date_pattern="dd/mm/yyyy"
    )

    due_date.pack(pady=10)

    def submit():

        book_id = (
            book_id_entry.get()
            .strip()
        )

        borrower = (
            borrower_entry.get()
            .strip()
        )

        student_id = (
            student_entry.get()
            .strip()
        )

        if book_id not in library:

            messagebox.showerror(
                "Error",
                "Book ID Not Found"
            )

            return

        if borrower == "":

            messagebox.showwarning(
                "Warning",
                "Enter Borrower Name"
            )

            return

        if student_id == "":

            messagebox.showwarning(
                "Warning",
                "Enter Student ID"
            )

            return

        if library[book_id]["borrowed"]:

            messagebox.showwarning(
                "Warning",
                "Book Already Borrowed"
            )

            return

        library[book_id]["borrowed"] = True

        library[book_id]["borrower"] = borrower

        library[book_id]["student_id"] = student_id

        library[book_id]["borrow_date"] = (
            datetime.now().strftime(
                "%d/%m/%Y"
            )
        )

        library[book_id]["return_date"] = (
            due_date.get()
        )

        save_data()

        refresh_table()

        messagebox.showinfo(
            "Success",
            "Book Borrowed Successfully"
        )

        borrow_window.destroy()

    tk.Button(
        borrow_window,
        text="Borrow Book",
        bg="#2980B9",
        fg="white",
        width=20,
        command=submit
    ).pack(pady=20)


# ==========================================
# RETURN BOOK WINDOW
# ==========================================
def return_book():

    return_window = tk.Toplevel(root)

    return_window.title(
        "Return Book"
    )

    return_window.geometry(
        "350x250"
    )

    return_window.configure(
        bg="#34495E"
    )

    tk.Label(
        return_window,
        text="Book ID",
        bg="#34495E",
        fg="white"
    ).pack(pady=10)

    book_id_entry = tk.Entry(
        return_window,
        width=30
    )

    book_id_entry.pack()

    def submit():

        book_id = (
            book_id_entry.get()
            .strip()
        )

        if book_id not in library:

            messagebox.showerror(
                "Error",
                "Book ID Not Found"
            )

            return

        if not library[book_id]["borrowed"]:

            messagebox.showwarning(
                "Warning",
                "Book Already Available"
            )

            return

        library[book_id]["borrowed"] = False

        library[book_id]["borrower"] = ""

        library[book_id]["student_id"] = ""

        library[book_id]["borrow_date"] = ""

        library[book_id]["return_date"] = ""

        save_data()

        refresh_table()

        messagebox.showinfo(
            "Success",
            "Book Returned Successfully"
        )

        return_window.destroy()

    tk.Button(
        return_window,
        text="Return Book",
        bg="#E67E22",
        fg="white",
        width=20,
        command=submit
    ).pack(pady=25)


# ==========================================
# SEARCH BOOK
# ==========================================
def search_book():

    keyword = (
        search_entry.get()
        .lower()
        .strip()
    )

    if keyword == "":

        refresh_table()

        return

    results = {}

    for book_id, info in library.items():

        if (
            keyword in book_id.lower()
            or
            keyword in info["title"].lower()
        ):

            results[book_id] = info

    refresh_table(results)


# ==========================================
# MAIN WINDOW
# ==========================================
root = tk.Tk()

root.title(
    "Library Management System"
)

root.geometry(
    "1200x700"
)

root.configure(
    bg="#2C3E50"
)

# ==========================================
# HEADING
# ==========================================
heading = tk.Label(
    root,
    text="📚 LIBRARY MANAGEMENT SYSTEM",
    font=("Arial", 22, "bold"),
    bg="#2C3E50",
    fg="white"
)

heading.pack(
    pady=15
)

# ==========================================
# STATISTICS FRAME
# ==========================================
stats_frame = tk.Frame(
    root,
    bg="#2C3E50"
)

stats_frame.pack(
    pady=10
)

total_label = tk.Label(
    stats_frame,
    text="📚 Total Books: 0",
    font=("Arial", 12, "bold"),
    bg="#2C3E50",
    fg="white"
)

total_label.grid(
    row=0,
    column=0,
    padx=20
)

borrowed_label = tk.Label(
    stats_frame,
    text="📕 Borrowed: 0",
    font=("Arial", 12, "bold"),
    bg="#2C3E50",
    fg="white"
)

borrowed_label.grid(
    row=0,
    column=1,
    padx=20
)

available_label = tk.Label(
    stats_frame,
    text="📗 Available: 0",
    font=("Arial", 12, "bold"),
    bg="#2C3E50",
    fg="white"
)

available_label.grid(
    row=0,
    column=2,
    padx=20
)

# ==========================================
# SEARCH BAR
# ==========================================
search_frame = tk.Frame(
    root,
    bg="#2C3E50"
)

search_frame.pack(
    pady=10
)

search_entry = tk.Entry(
    search_frame,
    width=40,
    font=("Arial", 11)
)

search_entry.grid(
    row=0,
    column=0,
    padx=5
)

search_button = tk.Button(
    search_frame,
    text="🔍 Search",
    bg="#16A085",
    fg="white",
    width=15,
    command=search_book
)

search_button.grid(
    row=0,
    column=1,
    padx=5
)

# ==========================================
# BUTTON FRAME
# ==========================================
button_frame = tk.Frame(
    root,
    bg="#2C3E50"
)

button_frame.pack(
    pady=15
)

register_button = tk.Button(
    button_frame,
    text="📚 Register Book",
    bg="#27AE60",
    fg="white",
    width=18,
    command=register_book
)

register_button.grid(
    row=0,
    column=0,
    padx=5
)

borrow_button = tk.Button(
    button_frame,
    text="📖 Borrow Book",
    bg="#2980B9",
    fg="white",
    width=18,
    command=borrow_book
)

borrow_button.grid(
    row=0,
    column=1,
    padx=5
)

return_button = tk.Button(
    button_frame,
    text="📕 Return Book",
    bg="#E67E22",
    fg="white",
    width=18,
    command=return_book
)

return_button.grid(
    row=0,
    column=2,
    padx=5
)

refresh_button = tk.Button(
    button_frame,
    text="🔄 Refresh",
    bg="#8E44AD",
    fg="white",
    width=18,
    command=refresh_table
)

refresh_button.grid(
    row=0,
    column=3,
    padx=5
)

# ==========================================
# TABLE FRAME
# ==========================================
table_frame = tk.Frame(
    root
)

table_frame.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=10
)

# ==========================================
# SCROLLBAR
# ==========================================
scrollbar = tk.Scrollbar(
    table_frame
)

scrollbar.pack(
    side="right",
    fill="y"
)

# ==========================================
# TREEVIEW TABLE
# ==========================================
columns = (
    "Book ID",
    "Title",
    "Borrower",
    "Student ID",
    "Status",
    "Register Date",
    "Borrow Date",
    "Due Date"
)

tree = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    yscrollcommand=scrollbar.set
)

for column in columns:

    tree.heading(
        column,
        text=column
    )

    tree.column(
        column,
        width=140,
        anchor="center"
    )

tree.pack(
    fill="both",
    expand=True
)

scrollbar.config(
    command=tree.yview
)

# ==========================================
# LOAD DATA
# ==========================================
load_data()

# ==========================================
# DISPLAY DATA
# ==========================================
refresh_table()

# ==========================================
# START PROGRAM
# ==========================================
root.mainloop()
