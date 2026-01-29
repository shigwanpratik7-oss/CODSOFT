contacts = {}

while True:
    print("\n--- CONTACT BOOK ---")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter name: ")
        phone = input("Enter phone: ")
        email = input("Enter email: ")
        address = input("Enter address: ")

        contacts[name] = {
            "phone": phone,
            "email": email,
            "address": address
        }

        print("Contact added!")

    elif choice == "2":
        if len(contacts) == 0:
            print("No contacts found.")
        else:
            for name in contacts:
                print("\nName:", name)
                print("Phone:", contacts[name]["phone"])
                print("Email:", contacts[name]["email"])
                print("Address:", contacts[name]["address"])

    elif choice == "3":
        search = input("Enter name to search: ")
        if search in contacts:
            print("Phone:", contacts[search]["phone"])
            print("Email:", contacts[search]["email"])
            print("Address:", contacts[search]["address"])
        else:
            print("Contact not found.")

    elif choice == "4":
        name = input("Enter name to delete: ")
        if name in contacts:
            del contacts[name]
            print("Contact deleted.")
        else:
            print("Contact not found.")

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice")
