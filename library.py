class Book:
    def __init__(self, title, author, number, category):
        self.title = title
        self.author = author
        self.number = number
        self.category = category
        self.available = True
        
    def borrow_book(self) :
        if self.available:
            self.available = False
            return "Book borrowed successfully "
        return "Book is already not available "

    def return_book(self) :
        if not self.available :
            self.available = True
            return "Book returned successfully "
        return "Book is already available "

class library:
    def __init__(self):
        self.books = []

    def add_book(self, title, author, number, category):
        for book in self.books :
            if book.number == number :
                return "Book already exists "
                
        new_book = Book(title, author, number, category)
        self.books.append(new_book)
        return "Book added successfully "

    def remove_book(self, number):
        for book in self.books :
            if book.number == number :
                self.books.remove(book)
                return "Book deleted successfully "
        return "Book not found"

    def search_book(self, number):
        
        for book in self.books :
            if book.number == number :
                return book
        return None

    def borrow_book(self, number):
        book = self.search_book(number)
        if book:
             return book.borrow_book()
        return "Book not found "

    def return_book(self, number):
        book = self.search_book(number)
        if book:
            return book.return_book()
        return "Book not found "

    def display_book(self):
        if len(self.books) == 0:
            return "No books found "
            
        for book in self.books:
            status = "Available" if book.available else "Borrowed"
            print(f""" 
            Title: {book.title}
            Author: {book.author} 
            Number: {book.number} 
            Category: {book.category} 
            Status: {status}
            """)
books = library()
b1 = books.add_book("Python", "Ahmed", 1, "Programming")
b2 = books.add_book("Java", "Ali", 2, "Programming")