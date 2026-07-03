from tkinter import *
from tkinter import ttk

from library import library
from functions import *

books = library()


root = Tk()
root.title("Library Management System")
root.geometry("950x650")
root.configure(bg="#F5F7FA")
root.resizable(False, False)


title = Label(
    root,
    text="📚 Library Management System",
    font=("Arial",22,"bold"),
    bg="#F5F7FA",
    fg="#1E3A8A"
)

title.pack(pady=20)


input_frame = Frame(
    root,
    bg="white",
    bd=2,
    relief=RIDGE
)

input_frame.pack(fill=X,padx=20,pady=10)


Label(
    input_frame,
    text="Title",
    font=("Arial",12,"bold"),
    bg="white"
).grid(row=0,column=0,padx=15,pady=15)

Label(
    input_frame,
    text="Author",
    font=("Arial",12,"bold"),
    bg="white"
).grid(row=1,column=0,padx=15,pady=15)

Label(
    input_frame,
    text="Number",
    font=("Arial",12,"bold"),
    bg="white"
).grid(row=0,column=2,padx=15,pady=15)

Label(
    input_frame,
    text="Category",
    font=("Arial",12,"bold"),
    bg="white"
).grid(row=1,column=2,padx=15,pady=15)


title_entry = Entry(
    input_frame,
    font=("Arial",12),
    width=25
)

author_entry = Entry(
    input_frame,
    font=("Arial",12),
    width=25
)

number_entry = Entry(
    input_frame,
    font=("Arial",12),
    width=25
)

category_entry = Entry(
    input_frame,
    font=("Arial",12),
    width=25
)

title_entry.grid(row=0,column=1,padx=10)
author_entry.grid(row=1,column=1,padx=10)
number_entry.grid(row=0,column=3,padx=10)
category_entry.grid(row=1,column=3,padx=10)


button_frame = Frame(
    root,
    bg="#F5F7FA"
)

button_frame.pack(pady=15)


tree = ttk.Treeview(
    root,
    columns=(
        "Number",
        "Title",
        "Author",
        "Category",
        "Status"
    ),
    show="headings",
    height=14
)

tree.heading("Number",text="Number")
tree.heading("Title",text="Title")
tree.heading("Author",text="Author")
tree.heading("Category",text="Category")
tree.heading("Status",text="Status")

tree.column("Number",width=90,anchor=CENTER)
tree.column("Title",width=220)
tree.column("Author",width=180)
tree.column("Category",width=180)
tree.column("Status",width=120,anchor=CENTER)

tree.pack(fill=BOTH,padx=20,pady=10)


Button(
    button_frame,
    text="Add Book",
    font=("Arial",11,"bold"),
    bg="#4CAF50",
    fg="white",
    width=15,
    command=lambda: add_book(
        books,
        title_entry,
        author_entry,
        number_entry,
        category_entry,
        tree
    )
).grid(row=0,column=0,padx=10,pady=10)

Button(
    button_frame,
    text="Delete Book",
    font=("Arial",11,"bold"),
    bg="#E53935",
    fg="white",
    width=15,
    command=lambda: remove_book(
        books,
        number_entry,
        tree
    )
).grid(row=0,column=1,padx=10,pady=10)

Button(
    button_frame,
    text="Search Book",
    font=("Arial",11,"bold"),
    bg="#1E88E5",
    fg="white",
    width=15,
    command=lambda: search_book(
        books,
        number_entry,
        tree
    )
).grid(row=0,column=2,padx=10,pady=10)

Button(
    button_frame,
    text="Borrow Book",
    font=("Arial",11,"bold"),
    bg="#FB8C00",
    fg="white",
    width=15,
    command=lambda: borrow_book(
        books,
        number_entry,
        tree
    )
).grid(row=1,column=0,padx=10,pady=10)

Button(
    button_frame,
    text="Return Book",
    font=("Arial",11,"bold"),
    bg="#8E24AA",
    fg="white",
    width=15,
    command=lambda: return_book(
        books,
        number_entry,
        tree
    )
).grid(row=1,column=1,padx=10,pady=10)

Button(
    button_frame,
    text="Display Books",
    font=("Arial",11,"bold"),
    bg="#546E7A",
    fg="white",
    width=15,
    command=lambda: display_books(
        books,
        tree
    )
).grid(row=1,column=2,padx=10,pady=10)


root.mainloop()