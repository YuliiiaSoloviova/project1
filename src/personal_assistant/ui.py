from personal_assistant.models import AddressBook, NoteBook, Record


def add_contact(book: AddressBook) -> None:
    name = input("Enter name: ").strip()

    while True:
        phone = input("Enter phone (10 digits): ").strip()
        try:
            test_record = Record(name)
            test_record.add_phone(phone)
            break
        except ValueError as error:
            print(f"Invalid phone: {error}")

    while True:
        email = input("Enter email: ").strip()
        try:
            test_record = Record(name)
            test_record.add_email(email)
            break
        except ValueError as error:
            print(f"Invalid email: {error}")

    address = input("Enter address: ").strip()

    while True:
        birthday = input("Enter birthday (DD.MM.YYYY): ").strip()
        try:
            test_record = Record(name)
            test_record.add_birthday(birthday)
            break
        except ValueError as error:
            print(f"Invalid birthday: {error}")

    record = book.find(name)
    if record is None:
        record = Record(name)
        book.add_record(record)

    record.add_phone(phone)
    record.add_email(email)
    record.add_address(address)
    record.add_birthday(birthday)

    print("Contact added successfully.")


def show_all_contacts(book: AddressBook) -> None:
    if not book.data:
        print("No contacts found.")
        return

    for record in book.data.values():
        print(record)


def search_contacts(book: AddressBook) -> None:
    query = input("Enter search query: ").strip()
    results = book.search(query)

    if not results:
        print("No matching contacts found.")
        return

    for record in results:
        print(record)


def edit_contact(book: AddressBook) -> None:
    current_name = input("Enter contact name to edit: ").strip()
    record = book.find(current_name)

    if record is None:
        print("Contact not found.")
        return

    print("Leave field empty if you do not want to change it.")
    new_name = input("New name: ").strip()
    new_address = input("New address: ").strip()

    new_email = None
    email_input = input("New email: ").strip()
    if email_input:
        while True:
            try:
                test_record = Record(current_name)
                test_record.add_email(email_input)
                new_email = email_input
                break
            except ValueError as error:
                print(f"Invalid email: {error}")
                email_input = input("New email: ").strip()
                if not email_input:
                    break

    new_birthday = None
    birthday_input = input("New birthday (DD.MM.YYYY): ").strip()
    if birthday_input:
        while True:
            try:
                test_record = Record(current_name)
                test_record.add_birthday(birthday_input)
                new_birthday = birthday_input
                break
            except ValueError as error:
                print(f"Invalid birthday: {error}")
                birthday_input = input("New birthday (DD.MM.YYYY): ").strip()
                if not birthday_input:
                    break

    book.edit_record(
        current_name=current_name,
        new_name=new_name or None,
        new_email=new_email,
        new_address=new_address or None,
        new_birthday=new_birthday,
    )

    change_phone = input("Do you want to edit phone numbers? (yes/no): ").strip().lower()
    if change_phone == "yes":
        action = input("Choose action: add / edit / remove: ").strip().lower()

        updated_record = book.find(new_name or current_name)
        if updated_record is None:
            print("Contact not found after update.")
            return

        if action == "add":
            while True:
                phone = input("Enter new phone: ").strip()
                try:
                    updated_record.add_phone(phone)
                    break
                except ValueError as error:
                    print(f"Invalid phone: {error}")

        elif action == "edit":
            old_phone = input("Enter old phone: ").strip()
            while True:
                new_phone = input("Enter new phone: ").strip()
                try:
                    updated_record.edit_phone(old_phone, new_phone)
                    break
                except ValueError as error:
                    print(f"Invalid phone: {error}")

        elif action == "remove":
            phone = input("Enter phone to remove: ").strip()
            updated_record.remove_phone(phone)

        else:
            print("Unknown phone action.")

    print("Contact updated successfully.")


def delete_contact(book: AddressBook) -> None:
    name = input("Enter contact name to delete: ").strip()
    book.delete(name)
    print("Contact deleted successfully.")


def show_upcoming_birthdays(book: AddressBook) -> None:
    days = int(input("Enter number of days: ").strip())
    birthdays = book.get_upcoming_birthdays(days)

    if not birthdays:
        print("No upcoming birthdays found.")
        return

    for item in birthdays:
        print(item)


def add_note(notebook: NoteBook) -> None:
    text = input("Enter note text: ").strip()
    tags_input = input("Enter tags (comma separated): ").strip()
    tags = [tag.strip() for tag in tags_input.split(",") if tag.strip()] if tags_input else []

    notebook.add_note(text, tags)
    print("Note added successfully.")


def show_all_notes(notebook: NoteBook) -> None:
    notes = notebook.show_all()

    if not notes:
        print("No notes found.")
        return

    for index, note in enumerate(notes, start=1):
        print(f"{index}. {note}")


def search_notes(notebook: NoteBook) -> None:
    mode = input("Search by text or tag? (text/tag): ").strip().lower()

    if mode == "text":
        keyword = input("Enter keyword: ").strip()
        results = notebook.find_by_text(keyword)
    elif mode == "tag":
        tag = input("Enter tag: ").strip()
        results = notebook.find_by_tag(tag)
    else:
        print("Invalid search mode.")
        return

    if not results:
        print("No matching notes found.")
        return

    for note in results:
        print(note)


def edit_note(notebook: NoteBook) -> None:
    show_all_notes(notebook)

    index = int(input("Enter note number to edit: ").strip()) - 1
    new_text = input("Enter new note text: ").strip()
    tags_input = input("Enter new tags (comma separated): ").strip()
    new_tags = [tag.strip() for tag in tags_input.split(",") if tag.strip()] if tags_input else []

    notebook.edit_note(index, new_text, new_tags)
    print("Note updated successfully.")


def delete_note(notebook: NoteBook) -> None:
    show_all_notes(notebook)

    index = int(input("Enter note number to delete: ").strip()) - 1
    notebook.delete_note(index)
    print("Note deleted successfully.")


def sort_notes_by_tags(notebook: NoteBook) -> None:
    sorted_notes = notebook.sort_by_tags()

    if not sorted_notes:
        print("No notes found.")
        return

    for note in sorted_notes:
        print(note)