FILE_NAME = "contacts.txt"

def add_contact():
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")

    with open(FILE_NAME, "a") as file:
        file.write(f"{name},{phone},{email}\n")

    print("Contact added successfully!")


def view_contacts():
    try:
        with open(FILE_NAME, "r") as file:
            contacts = file.readlines()
            if not contacts:
                print("No contacts found.")
                return

            for contact in contacts:
                name, phone, email = contact.strip().split(",")
                print("Name:", name, "Phone:", phone, "Email:", email)

    except FileNotFoundError:
        print("No contacts file found.")


def search_contact():
    search = input("Enter name to search: ").lower()
    found = False

    try:
        with open(FILE_NAME, "r") as file:
            for contact in file:
                name, phone, email = contact.strip().split(",")
                if search in name.lower():
                    print("Found:", name, phone, email)
                    found = True

        if not found:
            print("Contact not found.")

    except FileNotFoundError:
        print("No contacts file found.")


while True:
    print("\nContact Book")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Exit")

    choice = input("Choose (1-4): ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        view_contacts()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice")
