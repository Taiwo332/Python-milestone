library = []


def add_book():

    title = input("Enter book title: ")
    author = input("Enter author name: ")
    year = int(input("Enter year of publication: "))
    isbn = input("Enter ISBN: ")

    book = {"title": title,"author": author,"year": year,"isbn": isbn,"available": True}

    library.append(book)

    print("Book added successfully!")


def view_books():

    if len(library) == 0:
        print("No books in the library.")

    else:
        print("LIBRARY BOOKS")

        for book in library:
            print(f"Title: {book['title']}")
            print(f"Author: {book['author']}")
            print(f"Year: {book['year']}")
            print(f"ISBN: {book['isbn']}")
            print(f"Available: {book['available']}")



def update_book(isbn):

    for book in library:

        if book["isbn"] == isbn:

            new_title = input("Enter new title: ")
            new_author = input("Enter new author: ")
            new_year = int(input("Enter new year: "))
            new_isbn = input("Enter new ISBN: ")

            book["title"] = new_title
            book["author"] = new_author
            book["year"] = new_year
            book["isbn"] = new_isbn

            print("Book updated successfully!")
            return

    print("Book not found.")


def delete_book(isbn):

    for book in library:

        if book["isbn"] == isbn:

            library.remove(book)

            print("Book deleted successfully!")
            return

    print("Book not found.")


def search_book(title):

    for book in library:

        if book["title"] == title:

            print("\nBOOK FOUND")
            print(f"Title: {book['title']}")
            print(f"Author: {book['author']}")
            print(f"Year: {book['year']}")
            print(f"ISBN: {book['isbn']}")
            print(f"Available: {book['available']}")
            return

    print("Book not found.")


def borrow_book(isbn):

    for book in library:

        if book["isbn"] == isbn:

            if book["available"] == True:

                book["available"] = False

                print("Book borrowed successfully!")

            else:
                print("Book is already borrowed.")

            return

    print("Book not found.")


def return_book(isbn):

    for book in library:

        if book["isbn"] == isbn:

            if book["available"] == False:

                book["available"] = True

                print("Book returned successfully!")

            else:
                print("Book is already available.")

            return

    print("Book not found.")



while True:

    print("\nTHE LIBRARIAN")
    print("1. Add Book")
    print("2. View Books")
    print("3. Update Book")
    print("4. Delete Book")
    print("5. Search Book")
    print("6. Borrow Book")
    print("7. Return Book")
    print("8. Exit")

    choice = input("Enter your choice: ")


    if choice == "1":
        add_book()

    elif choice == "2":
        view_books()

    elif choice == "3":
        isbn = input("Enter ISBN to update: ")
        update_book(isbn)

    elif choice == "4":
        isbn = input("Enter ISBN to delete: ")
        delete_book(isbn)

    elif choice == "5":
        title = input("Enter exact title to search: ")
        search_book(title)

    elif choice == "6":
        isbn = input("Enter ISBN to borrow: ")
        borrow_book(isbn)

    elif choice == "7":
        isbn = input("Enter ISBN to return: ")
        return_book(isbn)

    elif choice == "8":
        print("Exiting The Librarian...")
        break

    else:
        print("Invalid choice.")