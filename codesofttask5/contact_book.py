import json
import os
import sys

# Constants
CONTACTS_FILE = "contacts.json"

# ANSI Color Codes
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'

def load_contacts():
    if os.path.exists(CONTACTS_FILE):
        try:
            with open(CONTACTS_FILE, 'r') as f:
                return json.load(f)
        except:
            return []
    return []

def save_contacts(contacts):
    with open(CONTACTS_FILE, 'w') as f:
        json.dump(contacts, f, indent=4)

def show_menu():
    print(f"\n{Colors.HEADER}{Colors.BOLD}--- CONTACT BOOK MANAGER ---{Colors.ENDC}")
    print(f"{Colors.OKCYAN}1.{Colors.ENDC} Add Contact")
    print(f"{Colors.OKCYAN}2.{Colors.ENDC} View Contact List")
    print(f"{Colors.OKCYAN}3.{Colors.ENDC} Search Contact")
    print(f"{Colors.OKCYAN}4.{Colors.ENDC} Update Contact")
    print(f"{Colors.OKCYAN}5.{Colors.ENDC} Delete Contact")
    print(f"{Colors.OKCYAN}6.{Colors.ENDC} Exit")

def add_contact(contacts):
    print(f"\n{Colors.BOLD}Add New Contact:{Colors.ENDC}")
    name = input("Enter Name: ").strip()
    phone = input("Enter Phone Number: ").strip()
    email = input("Enter Email: ").strip()
    address = input("Enter Address: ").strip()
    
    if name and phone:
        contacts.append({
            "name": name,
            "phone": phone,
            "email": email,
            "address": address
        })
        save_contacts(contacts)
        print(f"{Colors.OKGREEN}Contact added successfully!{Colors.ENDC}")
    else:
        print(f"{Colors.FAIL}Name and Phone Number are required.{Colors.ENDC}")

def view_contacts(contacts):
    if not contacts:
        print(f"\n{Colors.WARNING}No contacts found.{Colors.ENDC}")
        return
    
    print(f"\n{Colors.BOLD}{'Name':<20} {'Phone Number':<15}{Colors.ENDC}")
    print("-" * 35)
    for contact in contacts:
        print(f"{contact['name']:<20} {contact['phone']:<15}")

def search_contact(contacts):
    query = input(f"\n{Colors.BOLD}Enter Name or Phone Number to search: {Colors.ENDC}").strip().lower()
    results = [c for c in contacts if query in c['name'].lower() or query in c['phone']]
    
    if results:
        print(f"\n{Colors.OKGREEN}Search Results:{Colors.ENDC}")
        for c in results:
            print(f"{Colors.BOLD}Name:{Colors.ENDC} {c['name']}")
            print(f"{Colors.BOLD}Phone:{Colors.ENDC} {c['phone']}")
            print(f"{Colors.BOLD}Email:{Colors.ENDC} {c['email']}")
            print(f"{Colors.BOLD}Address:{Colors.ENDC} {c['address']}")
            print("-" * 20)
    else:
        print(f"\n{Colors.FAIL}No matching contacts found.{Colors.ENDC}")

def update_contact(contacts):
    view_contacts(contacts)
    if not contacts: return
    
    query = input(f"\n{Colors.BOLD}Enter the Name of the contact to update: {Colors.ENDC}").strip()
    for contact in contacts:
        if contact['name'].lower() == query.lower():
            print(f"{Colors.OKCYAN}Updating {contact['name']} (Leave blank to keep current value){Colors.ENDC}")
            new_phone = input(f"Phone [{contact['phone']}]: ").strip()
            new_email = input(f"Email [{contact['email']}]: ").strip()
            new_address = input(f"Address [{contact['address']}]: ").strip()
            
            if new_phone: contact['phone'] = new_phone
            if new_email: contact['email'] = new_email
            if new_address: contact['address'] = new_address
            
            save_contacts(contacts)
            print(f"{Colors.OKGREEN}Contact updated!{Colors.ENDC}")
            return
    
    print(f"{Colors.FAIL}Contact not found.{Colors.ENDC}")

def delete_contact(contacts):
    view_contacts(contacts)
    if not contacts: return
    
    query = input(f"\n{Colors.BOLD}Enter the Name of the contact to delete: {Colors.ENDC}").strip()
    for i, contact in enumerate(contacts):
        if contact['name'].lower() == query.lower():
            contacts.pop(i)
            save_contacts(contacts)
            print(f"{Colors.OKGREEN}Contact deleted!{Colors.ENDC}")
            return
            
    print(f"{Colors.FAIL}Contact not found.{Colors.ENDC}")

def main():
    contacts = load_contacts()
    while True:
        show_menu()
        choice = input(f"\n{Colors.BOLD}Select an option (1-6): {Colors.ENDC}").strip()
        
        if choice == '1':
            add_contact(contacts)
        elif choice == '2':
            view_contacts(contacts)
        elif choice == '3':
            search_contact(contacts)
        elif choice == '4':
            update_contact(contacts)
        elif choice == '5':
            delete_contact(contacts)
        elif choice == '6':
            print(f"\n{Colors.OKBLUE}Goodbye!{Colors.ENDC}")
            break
        else:
            print(f"{Colors.FAIL}Invalid choice.{Colors.ENDC}")

if __name__ == "__main__":
    main()
