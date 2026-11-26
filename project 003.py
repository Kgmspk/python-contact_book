import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("contacts.json")


def load_contacts() -> list[dict[str, str]]:
    """Load contacts from JSON. Starts empty if the file is missing or broken."""
    if not DATA_FILE.exists():
        return []

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except (json.JSONDecodeError, OSError):
        print("Warning: contacts.json is broken or unreadable. Starting empty.")
        return []

    if not isinstance(data, list):
        print("Warning: contacts.json has an invalid structure. Starting empty.")
        return []

    contacts = []
    for item in data:
        if isinstance(item, dict) and isinstance(item.get("name"), str):
            contacts.append(
                {
                    "name": item["name"],
                    "phone": str(item.get("phone", "")),
                    "email": str(item.get("email", "")),
                }
            )
    return contacts


def save_contacts(contacts: list[dict[str, str]]) -> None:
    """Save the current contact list to JSON."""
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(contacts, file, indent=2, ensure_ascii=False)


def display_contacts(
    contacts: list[dict[str, str]], indices: list[int] | None = None
) -> None:
    if not contacts:
        print("\nNo contacts found.")
        return

    print("\n--- Contacts ---")
    for pos, contact in enumerate(contacts):
        num = (indices[pos] + 1) if indices is not None else (pos + 1)
        email_part = f" | Email: {contact['email']}" if contact["email"] else ""
        print(f"{num}. {contact['name']} | Phone: {contact['phone']}{email_part}")


def add_contact(contacts: list[dict[str, str]]) -> None:
    name = input("Name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    phone = input("Phone: ").strip()
    email = input("Email (optional): ").strip()

    contacts.append({"name": name, "phone": phone, "email": email})
    save_contacts(contacts)
    print(f"Added '{name}'.")


def search_contacts(contacts: list[dict[str, str]]) -> None:
    query = input("Search name: ").strip().lower()
    if not query:
        print("Please enter a search term.")
        return

    matches = []
    match_indices = []
    for idx, contact in enumerate(contacts):
        if query in contact["name"].lower():
            matches.append(contact)
            match_indices.append(idx)

    if not matches:
        print(f"No contacts matching '{query}'.")
        return

    display_contacts(matches, indices=match_indices)


def select_contact_index(
    contacts: list[dict[str, str]], action: str
) -> int | None:
    if not contacts:
        print("\nNo contacts available.")
        return None

    display_contacts(contacts)
    choice = input(
        f"\nEnter contact number to {action} (or press Enter to cancel): "
    ).strip()
    if not choice:
        return None

    if not choice.isdigit():
        print("Invalid number.")
        return None

    index = int(choice) - 1
    if 0 <= index < len(contacts):
        return index

    print("Contact number out of range.")
    return None


def edit_contact(contacts: list[dict[str, str]]) -> None:
    index = select_contact_index(contacts, "edit")
    if index is None:
        return

    contact = contacts[index]
    print("Press Enter to keep the current value.")

    new_name = input(f"Name [{contact['name']}]: ").strip()
    new_phone = input(f"Phone [{contact['phone']}]: ").strip()
    new_email = input(f"Email [{contact['email']}]: ").strip()

    if new_name:
        contact["name"] = new_name
    if new_phone:
        contact["phone"] = new_phone
    if new_email:
        contact["email"] = new_email

    save_contacts(contacts)
    print(f"Updated '{contact['name']}'.")


def delete_contact(contacts: list[dict[str, str]]) -> None:
    index = select_contact_index(contacts, "delete")
    if index is None:
        return

    contact = contacts[index]
    confirm = input(f"Delete '{contact['name']}'? (y/n): ").strip().lower()
    if confirm == "y":
        contacts.pop(index)
        save_contacts(contacts)
        print(f"Deleted '{contact['name']}'.")
    else:
        print("Delete cancelled.")


def main() -> None:
    contacts = load_contacts()

    while True:
        print("\n=== Contact Book ===")
        print("1. Add contact")
        print("2. List contacts")
        print("3. Search contacts")
        print("4. Edit contact")
        print("5. Delete contact")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            display_contacts(contacts)
        elif choice == "3":
            search_contacts(contacts)
        elif choice == "4":
            edit_contact(contacts)
        elif choice == "5":
            delete_contact(contacts)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-6.")


if __name__ == "__main__":
    main()
