from tkinter import messagebox, END


def clear_entries(title_entry, author_entry, number_entry, category_entry):
    title_entry.delete(0, END)
    author_entry.delete(0, END)
    number_entry.delete(0, END)
    category_entry.delete(0, END)


def display_books(books, tree):

    tree.delete(*tree.get_children())

    for book in books.books:

        status = "Available" if book.available else "Borrowed"

        tree.insert(
            "",
            END,
            values=(
                book.number,
                book.title,
                book.author,
                book.category,
                status
            )
        )


def add_book(
    books,
    title_entry,
    author_entry,
    number_entry,
    category_entry,
    tree
):

    if (
        title_entry.get() == ""
        or author_entry.get() == ""
        or number_entry.get() == ""
        or category_entry.get() == ""
    ):

        messagebox.showerror("Error", "Please fill all fields")
        return

    try:
        number = int(number_entry.get())

    except:

        messagebox.showerror("Error", "Number must be Integer")
        return

    message = books.add_book(
        title_entry.get(),
        author_entry.get(),
        number,
        category_entry.get()
    )

    messagebox.showinfo("Result", message)

    clear_entries(
        title_entry,
        author_entry,
        number_entry,
        category_entry
    )

    display_books(books, tree)


def remove_book(
    books,
    number_entry,
    tree
):

    if number_entry.get() == "":

        messagebox.showerror("Error", "Enter Book Number")
        return

    try:
        number = int(number_entry.get())

    except:

        messagebox.showerror("Error", "Number must be Integer")
        return

    message = books.remove_book(number)

    messagebox.showinfo("Result", message)

    display_books(books, tree)



def search_book(
    books,
    number_entry,
    tree
):

    if number_entry.get() == "":

        messagebox.showerror("Error", "Enter Book Number")
        return

    try:
        number = int(number_entry.get())

    except:

        messagebox.showerror("Error", "Number must be Integer")
        return

    tree.delete(*tree.get_children())

    book = books.search_book(number)

    if book is None:

        messagebox.showerror("Result", "Book not found")
        return

    status = "Available" if book.available else "Borrowed"

    tree.insert(
        "",
        END,
        values=(
            book.number,
            book.title,
            book.author,
            book.category,
            status
        )
    )



def borrow_book(
    books,
    number_entry,
    tree
):

    if number_entry.get() == "":

        messagebox.showerror("Error", "Enter Book Number")
        return

    try:
        number = int(number_entry.get())

    except:

        messagebox.showerror("Error", "Number must be Integer")
        return

    message = books.borrow_book(number)

    messagebox.showinfo("Result", message)

    display_books(books, tree)


def return_book(
    books,
    number_entry,
    tree
):

    if number_entry.get() == "":

        messagebox.showerror("Error", "Enter Book Number")
        return

    try:
        number = int(number_entry.get())

    except:

        messagebox.showerror("Error", "Number must be Integer")
        return

    message = books.return_book(number)

    messagebox.showinfo("Result", message)

    display_books(books, tree)