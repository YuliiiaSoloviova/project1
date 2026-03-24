from personal_assistant.models import AddressBook, NoteBook
from personal_assistant.storage import load_data, save_data
from personal_assistant.ui import (
    add_contact,
    add_note,
    delete_contact,
    delete_note,
    edit_contact,
    edit_note,
    search_contacts,
    search_notes,
    show_all_contacts,
    show_all_notes,
    show_upcoming_birthdays,
    sort_notes_by_tags,
)


CONTACTS_FILE = "addressbook.pkl"
NOTES_FILE = "notebook.pkl"


def print_menu() -> None:
    print("\nPersonal Assistant")
    print("1. Add contact")
    print("2. Show all contacts")
    print("3. Search contacts")
    print("4. Edit contact")
    print("5. Delete contact")
    print("6. Upcoming birthdays")
    print("7. Add note")
    print("8. Show all notes")
    print("9. Search notes")
    print("10. Edit note")
    print("11. Delete note")
    print("12. Sort notes by tags")
    print("13. Exit")


def main() -> None:
    book = load_data(CONTACTS_FILE, AddressBook())
    notebook = load_data(NOTES_FILE, NoteBook())

    while True:
        print_menu()
        choice = input("Choose an option: ").strip()
        print()  # гарний відступ

        try:
            if choice == "1":
                add_contact(book)
                save_data(book, CONTACTS_FILE)
            elif choice == "2":
                show_all_contacts(book)
            elif choice == "3":
                search_contacts(book)
            elif choice == "4":
                edit_contact(book)
                save_data(book, CONTACTS_FILE)
            elif choice == "5":
                delete_contact(book)
                save_data(book, CONTACTS_FILE)
            elif choice == "6":
                show_upcoming_birthdays(book)
            elif choice == "7":
                add_note(notebook)
                save_data(notebook, NOTES_FILE)
            elif choice == "8":
                show_all_notes(notebook)
            elif choice == "9":
                search_notes(notebook)
            elif choice == "10":
                edit_note(notebook)
                save_data(notebook, NOTES_FILE)
            elif choice == "11":
                delete_note(notebook)
                save_data(notebook, NOTES_FILE)
            elif choice == "12":
                sort_notes_by_tags(notebook)
            elif choice == "13":
                save_data(book, CONTACTS_FILE)
                save_data(notebook, NOTES_FILE)
                print("Goodbye!")
                break
            else:
                print("Invalid option.\n")

        except Exception as error:
            print(f"Error: {error}\n")


if __name__ == "__main__":
    main()