import json
import os

FILE_NAME = "books.json"

class Book:

    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_borrowed = False

    def display_book(self):
        print("Book ID :", self.book_id)
        print("Title   :", self.title)
        print("Author  :", self.author)

        if self.is_borrowed == True:
            print("Status  : Borrowed")
        else:
            print("Status  : Available")

    def to_dictionary(self):

        data = {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "is_borrowed": self.is_borrowed,
            "type": "Book"
        }

        return data

class ScienceBook(Book):

    def __init__(self, book_id, title, author):
        super().__init__(book_id, title, author)

    def to_dictionary(self):

        data = {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "is_borrowed": self.is_borrowed,
            "type": "ScienceBook"
        }

        return data


class HistoryBook(Book):

    def __init__(self, book_id, title, author):
        super().__init__(book_id, title, author)

    def to_dictionary(self):

        data = {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "is_borrowed": self.is_borrowed,
            "type": "HistoryBook"
        }

        return data

class Library:

    def __init__(self):
        self.books = []
        self.load_books()

    def add_book(self):

        book_id = input("Enter Book ID : ")
        title = input("Enter Title : ")
        author = input("Enter Author : ")

        print("\nSelect Book Type")
        print("1. Science Book")
        print("2. History Book")

        choice = input("Enter choice : ")

        if choice == "1":
            book = ScienceBook(book_id, title, author)

        elif choice == "2":
            book = HistoryBook(book_id, title, author)

        else:
            book = Book(book_id, title, author)

        self.books.append(book)

        self.save_books()

        print("\nBook Added Successfully")

    def view_books(self):

        if len(self.books) == 0:
            print("\nNo books available")
            return

        print("\n----- BOOK LIST -----")

        for book in self.books:
            print()
            book.display_book()
            print("-------------------")

    def search_book(self):

        search_title = input("Enter book title to search : ")

        found = False

        for book in self.books:

            if book.title.lower() == search_title.lower():
                print("\nBook Found")
                book.display_book()
                found = True

        if found == False:
            print("\nBook not found")

    
    def borrow_book(self):

        book_id = input("Enter Book ID : ")

        found = False

        for book in self.books:

            if book.book_id == book_id:

                found = True

                if book.is_borrowed == True:
                    print("\nBook already borrowed")

                else:
                    book.is_borrowed = True
                    self.save_books()
                    print("\nBook borrowed successfully")

        if found == False:
            print("\nBook not found")

    def return_book(self):

        book_id = input("Enter Book ID : ")

        found = False

        for book in self.books:

            if book.book_id == book_id:

                found = True

                if book.is_borrowed == False:
                    print("\nBook is already available")

                else:
                    book.is_borrowed = False
                    self.save_books()
                    print("\nBook returned successfully")

        if found == False:
            print("\nBook not found")

    
    def save_books(self):

        data = []

        for book in self.books:
            data.append(book.to_dictionary())

        file = open(FILE_NAME, "w")

        json.dump(data, file, indent=4)

        file.close()

    def load_books(self):

        if os.path.exists(FILE_NAME):

            file = open(FILE_NAME, "r")

            data = json.load(file)

            file.close()

            for item in data:

                if item["type"] == "ScienceBook":
                    book = ScienceBook(
                        item["book_id"],
                        item["title"],
                        item["author"]
                    )

                elif item["type"] == "HistoryBook":
                    book = HistoryBook(
                        item["book_id"],
                        item["title"],
                        item["author"]
                    )

                else:
                    book = Book(
                        item["book_id"],
                        item["title"],
                        item["author"]
                    )

                book.is_borrowed = item["is_borrowed"]

                self.books.append(book)

library = Library()

while True:

    print("\n====== LIBRARY MANAGEMENT SYSTEM ======")

    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Borrow Book")
    print("5. Return Book")
    print("6. Exit")

    choice = input("Enter your choice : ")

    if choice == "1":
        library.add_book()

    elif choice == "2":
        library.view_books()

    elif choice == "3":
        library.search_book()

    elif choice == "4":
        library.borrow_book()

    elif choice == "5":
        library.return_book()

    elif choice == "6":
        print("\nThank You")
        break

    else:
        print("\nInvalid Choice")