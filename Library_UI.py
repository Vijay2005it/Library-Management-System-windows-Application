from tkinter import *
from tkinter import messagebox, simpledialog, ttk
from datetime import datetime
from Library_DB import Library

data = Library("books.db")

# --- Root Window ---
window = Tk()
window.withdraw()

# --- Login ---
def login():
    username = simpledialog.askstring("Login", "Enter Username", parent=window)
    password = simpledialog.askstring("Login", "Enter Password", show="*", parent=window)
    if username == "vijay" and password == "1234":
        messagebox.showinfo("Success", "Login successful! Welcome Admin", parent=window)
        window.deiconify()
    else:
        messagebox.showerror("Error", "Username or Password is incorrect", parent=window)
        window.destroy()

login()

# --- Main Window ---
window.geometry("900x450")
window.title("Library Management System")

main_frm = Frame(window)
main_frm.place(x=0, y=0)

# --- Entry Fields ---
Label(main_frm, text="Title", font=("Arial", 15, "bold")).grid(row=0, column=0, padx=10, pady=10)
title_entry = Entry(main_frm, font=("Arial", 15, "bold"))
title_entry.grid(row=0, column=1, padx=10)

Label(main_frm, text="Author", font=("Arial", 15, "bold")).grid(row=1, column=0, padx=10)
author_entry = Entry(main_frm, font=("Arial", 15, "bold"))
author_entry.grid(row=1, column=1, padx=10)

Label(main_frm, text="Year", font=("Arial", 15, "bold")).grid(row=2, column=0, padx=10)
year_entry = Entry(main_frm, font=("Arial", 15, "bold"))
year_entry.grid(row=2, column=1, padx=10, pady=10)

# --- Treeview ---
tree_frm = Frame(main_frm)
tree_frm.grid(row=3, column=0, columnspan=5, padx=10, pady=10, sticky="nsew")

main_frm.grid_rowconfigure(3, weight=1)
main_frm.grid_columnconfigure(0, weight=1)

columns = ["ID", "Book Title", "Author", "Year", "Isused", "Students", "Date"]
tree = ttk.Treeview(tree_frm, columns=columns, show="headings")

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, anchor="center", width=120)

tree.pack(fill=BOTH, expand=True)

# --- Functions ---
def refresh():
    for item in tree.get_children():
        tree.delete(item)
    rows = data.fetch_all()
    for row in rows:
        id_val, title, author, year, issued, student, date = row
        tree.insert("", "end", values=(id_val, title, author, year, issued, student, date))

def view_all():
    refresh()

def add_book():
    title = title_entry.get().strip()
    author = author_entry.get().strip()
    year = year_entry.get().strip()
    if not title or not author or not year:
        messagebox.showerror("Error", "Please fill all fields.")
        return
    issued = "No"
    student = ""
    date = datetime.now().strftime("%d-%m-%Y")
    data.add_book(title, author, year, issued, student, date)
    refresh()
    title_entry.delete(0, END)
    author_entry.delete(0, END)
    year_entry.delete(0, END)

def issue_book():
    selected_item = tree.focus()
    if not selected_item:
        messagebox.showerror("Error", "Please select a book to issue.")
        return
    values = tree.item(selected_item, "values")
    book_id = int(values[0])
    issued_status = values[4]
    if issued_status == "Yes":
        messagebox.showwarning("Warning", "Book is already issued.")
        return
    student_name = simpledialog.askstring("Issue Book", "Enter Student Name:")
    if not student_name:
        return
    data.issue_book(book_id, student_name)
    tree.set(selected_item, column="Isused", value="Yes")
    tree.set(selected_item, column="Students", value=student_name)
    messagebox.showinfo("Success", f"Book ID {book_id} issued to {student_name} successfully!")

def return_book():
    selected_item = tree.focus()
    if not selected_item:
        messagebox.showerror("Error", "Please select a book to return.")
        return
    values = tree.item(selected_item, "values")
    book_id = int(values[0])
    issued_status = values[4]
    if issued_status == "No":
        messagebox.showwarning("Warning", "Book is already returned.")
        return
    data.return_book(book_id)
    tree.set(selected_item, column="Isused", value="No")
    tree.set(selected_item, column="Students", value="")
    messagebox.showinfo("Success", f"Book ID {book_id} returned successfully!")

def delete_book():
    selected_item = tree.focus()
    if not selected_item:
        messagebox.showerror("Error", "Please select a book to delete.")
        return
    values = tree.item(selected_item, "values")
    book_id = int(values[0])
    confirm = messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete Book ID {book_id}?")
    if not confirm:
        return
    data.delete_book(book_id)
    tree.delete(selected_item)
    messagebox.showinfo("Success", f"Book ID {book_id} deleted successfully!")

def search():
    keyword = simpledialog.askstring("Search Book", "Enter Book Title or Author:")
    if not keyword:
        return
    for item in tree.get_children():
        tree.delete(item)
    rows = data.search(keyword)
    for row in rows:
        id_val, title, author, year, issued, student, date = row
        tree.insert("", "end", values=(id_val, title, author, year, issued, student, date))


# --- Buttons ---
Button(main_frm, text="Add Book", font=("Arial", 12, "bold"), width=10, command=add_book).grid(row=0, column=2, padx=20)
Button(main_frm, text="View All", font=("Arial", 12, "bold"), width=10, command=view_all).grid(row=0, column=3, padx=20)
Button(main_frm, text="Issue Book", font=("Arial", 12, "bold"), width=10, command=issue_book).grid(row=0, column=4, padx=20)
Button(main_frm, text="Search", font=("Arial", 12, "bold"), width=10, command=search).grid(row=1, column=2, padx=20)
Button(main_frm, text="Delete", font=("Arial", 12, "bold"), width=10, command=delete_book).grid(row=1, column=3, padx=20)
Button(main_frm, text="Return Book", font=("Arial", 12, "bold"), width=10, command=return_book).grid(row=1, column=4, padx=20)

# --- Main loop ---
window.mainloop()
