# LIBRARY MANAGEMENT SYSTEM
books = []

while True:

    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. View All Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Delete Book")
    print("7. Exit")

    choice = input("Enter your choice: ")

    # ADD BOOK
    if choice == "1":

        book_name = input("Enter book name: ")
        author = input("Enter author name: ")
        quantity = int(input("Enter quantity: "))

        book = {
            "name": book_name,
            "author": author,
            "quantity": quantity,
            "issued": 0
        }

        books.append(book)
        print("Book Added Successfully!")

    # VIEW ALL BOOKS
    elif choice == "2":
        if len(books) == 0:
            print("No Books Available!")

        else:
            print("\n----- BOOK DETAILS -----")
            for i in range(len(books)):
                print("\nBook ID:", i + 1)
                print("Book Name:", books[i]["name"])
                print("Author:", books[i]["author"])
                print("Available Quantity:", books[i]["quantity"])
                print("Issued Books:", books[i]["issued"])

    # SEARCH BOOK
    elif choice == "3":

        search_name = input("Enter book name to search: ")
        found = False  #initially empty

        for book in books:
            if book["name"].lower() == search_name.lower():

                print("\nBook Found!")
                print("Book Name:", book["name"])
                print("Author:", book["author"])
                print("Available Quantity:", book["quantity"])

                found = True

        if found == False:
            print("Book Not Found!")

    # ISSUE BOOK
    elif choice == "4":

        issue_name = input("Enter book name to issue: ")
        found = False

        for book in books:
            if book["name"].lower() == issue_name.lower():

                found = True

                if book["quantity"] > 0:

                    book["quantity"] = book["quantity"] - 1
                    book["issued"] = book["issued"] + 1

                    print("Book Issued Successfully!")

                else:
                    print("Book Not Available!")

        if found == False:
            print("Book Not Found!")

    # RETURN BOOK
    elif choice == "5":

        return_name = input("Enter book name to return: ")
        found = False

        for book in books:
            if book["name"].lower() == return_name.lower():

                found = True

                if book["issued"] > 0:

                    book["issued"] = book["issued"] - 1
                    book["quantity"] = book["quantity"] + 1

                    print("Book Returned Successfully!")

                else:
                    print("No Issued Books to Return!")

        if found == False:
            print("Book Not Found!")

    # DELETE BOOK
    elif choice == "6":

        delete_name = input("Enter book name to delete: ")
        found = False

        for book in books:

            if book["name"].lower() == delete_name.lower():
                found = True

                if book["issued"] == 0:

                    books.remove(book)

                    print("Book Deleted Successfully!")

                else:
                    print("Cannot Delete! Book is Currently Issued.")
                break

        if found == False:
            print("Book Not Found!")

    # EXIT
    elif choice == "7":
        print("Thank You for Using Library Management System!")
        break

    else:
        print("Invalid Choice! Please Try Again.")