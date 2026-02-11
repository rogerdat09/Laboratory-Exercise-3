class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
        self.available = True

    def borrow_book(self):
        if self.available:
            self.available = False
            print("You have successfully borrowed the book.")
        else:
            print("Sorry, this book is already borrowed.")

    def return_book(self):
        if not self.available:
            self.available = True
            print("Book returned successfully.")
        else:
            print("This book is already available.")

    def display_info(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print("Publication Year:", self.year)
        if self.available:
            print("Status: Available")
        else:
            print("Status: Borrowed")
        print("---------------------------")


# ---- Main Program ----
books = []

while True:
    print("\nLibrary Book Management System")
    print("1 - Add Book")
    print("2 - Borrow Book")
    print("3 - Return Book")
    print("4 - Display All Books")
    print("5 - Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        title = input("Enter book title: ")
        author = input("Enter author name: ")
        year = input("Enter publication year: ")

        new_book = Book(title, author, year)
        books.append(new_book)
        print("Book added successfully.")

    elif choice == "2":
        if len(books) == 0:
            print("No books available.")
        else:
            print("\nAvailable Books:")
            for i in range(len(books)):
                print(str(i + 1) + " - " + books[i].title)

            num = int(input("Select book number to borrow: "))
            if 1 <= num <= len(books):
                books[num - 1].borrow_book()
            else:
                print("Invalid selection.")

    elif choice == "3":
        if len(books) == 0:
            print("No books available.")
        else:
            print("\nBooks:")
            for i in range(len(books)):
                print(str(i + 1) + " - " + books[i].title)

            num = int(input("Select book number to return: "))
            if 1 <= num <= len(books):
                books[num - 1].return_book()
            else:
                print("Invalid selection.")

    elif choice == "4":
        if len(books) == 0:
            print("No books added yet.")
        else:
            print("\nLibrary Books:")
            for book in books:
                book.display_info()

    elif choice == "5":
        print("Program ended.")
        break

    else:
        print("Invalid choice. Please try again.")
