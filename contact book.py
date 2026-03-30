# Contact Book CLI

contacts = []

def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone: ")
    email = input("Enter email: ")
    
    contact = {"name": name, "phone": phone, "email": email}
    contacts.append(contact)
    
    print("Contact added successfully!\n")

def view_contacts():
    if not contacts:
        print("No contacts found.\n")
        return
    
    print("\nAll Contacts:")
    for i, contact in enumerate(contacts, start=1):
        print(f"{i}. Name: {contact['name']}, Phone: {contact['phone']}, Email: {contact['email']}")
    print()

def search_contact():
    search_name = input("Enter name to search: ")
    found = False
    
    for contact in contacts:
        if contact["name"].lower() == search_name.lower():
            print("Contact found:")
            print(f"Name: {contact['name']}, Phone: {contact['phone']}, Email: {contact['email']}\n")
            found = True
    
    if not found:
        print("Contact not found.\n")

def delete_contact():
    name = input("Enter name to delete: ")
    
    for contact in contacts:
        if contact["name"].lower() == name.lower():
            contacts.remove(contact)
            print("Contact deleted successfully!\n")
            return
    
    print("Contact not found.\n")

# Main loop
while True:
    print("===== Contact Book =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == '1':
        add_contact()
    elif choice == '2':
        view_contacts()
    elif choice == '3':
        search_contact()
    elif choice == '4':
        delete_contact()
    elif choice == '5':
        print("Exiting Contact Book. Goodbye!")
        break
    else:
        print("Invalid choice! Try again.\n")