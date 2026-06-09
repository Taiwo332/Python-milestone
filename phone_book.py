phone_book = []


def add_contact():
    name = input("Enter name: ").capitalize()
    phone_number = input("Enter phone number: ")

    contact = {
        "name": name,
        "phone_number": phone_number,
        "favorite": False
    }

    phone_book.append(contact)

    print("Contact added successfully!")


def view_contacts():

    if len(phone_book) == 0:
        print("No contacts found.")

    else:
        print("CONTACT LIST")

        for contact in phone_book:
            print(f"Name: {contact['name']}")
            print(f"Phone Number: {contact['phone_number']}")
            print(f"Favorite: {contact['favorite']}")



def update_contact(name):

    for contact in phone_book:

        if contact["name"] == name:

            new_name = input("Enter new name: ")
            new_phone = input("Enter new phone number: ")

            contact["name"] = new_name
            contact["phone_number"] = new_phone

            print("Contact updated successfully!")
            return

    print("Contact not found.")


def delete_contact(name):

    for contact in phone_book:

        if contact["name"] == name:

            phone_book.remove(contact)

            print("Contact deleted successfully!")
            return

    print("Contact not found.")


def search_contact(name):

    for contact in phone_book:

        if contact["name"] == name:

            print("\nContact Found")
            print(f"Name: {contact['name']}")
            print(f"Phone Number: {contact['phone_number']}")
            print(f"Favorite: {contact['favorite']}")
            return

    print("Contact not found.")


def mark_favorite(name):

    for contact in phone_book:

        if contact["name"] == name:

            contact["favorite"] = True

            print("Contact marked as favorite!")
            return

    print("Contact not found.")


def unmark_favorite(name):

    for contact in phone_book:

        if contact["name"] == name:

            contact["favorite"] = False

            print("Contact removed from favorites!")
            return

    print("Contact not found.")



while True:

    print("\nPHONE BOOK MANAGER")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. Search Contact")
    print("6. Mark Favorite")
    print("7. Unmark Favorite")
    print("8. Exit")

    choice = input("Enter your choice: ")


    if choice == "1":
        add_contact()

    elif choice == "2":
        view_contacts()

    elif choice == "3":
        name = input("Enter name to update: ").capitalize()
        update_contact(name)

    elif choice == "4":
        name = input("Enter name to delete: ")
        delete_contact(name)

    elif choice == "5":
        name = input("Enter exact name to search: ")
        search_contact(name)

    elif choice == "6":
        name = input("Enter name to mark favorite: ")
        mark_favorite(name)

    elif choice == "7":
        name = input("Enter name to unmark favorite: ")
        unmark_favorite(name)

    elif choice == "8":
        print("Exiting Phone Book Manager...")
        break

    else:
        print("Invalid choice.")