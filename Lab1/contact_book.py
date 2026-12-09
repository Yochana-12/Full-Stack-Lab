contacts = []
def add_contact():
    name = input("Enter contact name: ")
    phone = input("Enter phone number: ")
    if phone.isdigit() and len(phone) == 10:
        contact = {"name": name, "phone": phone}
        contacts.append(contact)
        print("Contact added successfully!")
    else:
        print("Invalid phone number! Enter exactly 10 digits.")
def view_contacts():
    if len(contacts) == 0:
        print("No contacts available.")
    else:
        for contact in contacts:
            print("Name:", contact["name"])
            print("Phone:", contact["phone"])
def search_contact():
    name = input("Enter name to search: ")
    found = False
    for contact in contacts:
        if contact["name"].lower() == name.lower():
            print("Contact Found!")
            print("Name:", contact["name"])
            print("Phone:", contact["phone"])
            found = True
            break
    if not found:
        print("Contact not found.")
while True:
    print("1. Add Contact")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        add_contact()
    elif choice == "2":
        view_contacts()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        print("Thank you for using Contact Book!")
        break
    else:
        print("Invalid choice! Please try again.")
