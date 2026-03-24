from __future__ import annotations

from collections import UserDict
from dataclasses import dataclass, field
from datetime import date, datetime
import re
from typing import Optional


class Field:
    def __init__(self, value: str) -> None:
        self.value = value

    def __str__(self) -> str:
        return str(self.value)


class Name(Field):
    pass


class Address(Field):
    pass


class Phone(Field):
    def __init__(self, value: str) -> None:
        if not self._is_valid_phone(value):
            raise ValueError("Phone number must contain exactly 10 digits.")
        super().__init__(value)

    @staticmethod
    def _is_valid_phone(value: str) -> bool:
        return bool(re.fullmatch(r"\d{10}", value))


class Email(Field):
    def __init__(self, value: str) -> None:
        if not self._is_valid_email(value):
            raise ValueError("Invalid email format.")
        super().__init__(value)

    @staticmethod
    def _is_valid_email(value: str) -> bool:
        return bool(re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", value))


class Birthday(Field):
    def __init__(self, value: str) -> None:
        try:
            parsed_date = datetime.strptime(value, "%d.%m.%Y").date()
        except ValueError:
            # розбираємо вручну для кращого меседжу
            try:
                day, month, year = map(int, value.split("."))
            except Exception:
                raise ValueError("Invalid format. Use DD.MM.YYYY")

            if not (1 <= month <= 12):
                raise ValueError(f"Month {month} is invalid. Must be between 1 and 12.")

            if month == 2 and day > 29:
                raise ValueError("February cannot have more than 29 days.")

            if month == 2 and day == 29:
                # перевірка високосного року
                if not (year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)):
                    raise ValueError(f"{year} is not a leap year. February has only 28 days.")

            if day < 1 or day > 31:
                raise ValueError(f"Day {day} is invalid.")

            if month in [4, 6, 9, 11] and day > 30:
                raise ValueError(f"Month {month} has only 30 days.")

            raise ValueError("Invalid date.")

        super().__init__(value)
        self.date = parsed_date

class Record:
    def __init__(self, name: str) -> None:
        self.name = Name(name)
        self.phones: list[Phone] = []
        self.email: Optional[Email] = None
        self.address: Optional[Address] = None
        self.birthday: Optional[Birthday] = None

    def add_phone(self, phone: str) -> None:
        self.phones.append(Phone(phone))

    def remove_phone(self, phone: str) -> None:
        for item in self.phones:
            if item.value == phone:
                self.phones.remove(item)
                return
        raise ValueError("Phone number not found.")

    def edit_phone(self, old_phone: str, new_phone: str) -> None:
        for i, item in enumerate(self.phones):
            if item.value == old_phone:
                self.phones[i] = Phone(new_phone)
                return
        raise ValueError("Phone number not found.")

    def find_phone(self, phone: str) -> Optional[Phone]:
        for item in self.phones:
            if item.value == phone:
                return item
        return None

    def add_email(self, email: str) -> None:
        self.email = Email(email)

    def add_address(self, address: str) -> None:
        self.address = Address(address)

    def add_birthday(self, birthday: str) -> None:
        self.birthday = Birthday(birthday)

    def edit_name(self, new_name: str) -> None:
        self.name = Name(new_name)

    def __str__(self) -> str:
        phones = ", ".join(phone.value for phone in self.phones) if self.phones else "No phones"
        email = self.email.value if self.email else "No email"
        address = self.address.value if self.address else "No address"
        birthday = self.birthday.value if self.birthday else "No birthday"

        return (
            f"Name: {self.name.value} | "
            f"Phones: {phones} | "
            f"Email: {email} | "
            f"Address: {address} | "
            f"Birthday: {birthday}"
        )


def get_birthday_for_year(original_date: date, year: int) -> date:
    try:
        return original_date.replace(year=year)
    except ValueError:
        return date(year, 2, 28)


class AddressBook(UserDict):
    def add_record(self, record: Record) -> None:
        self.data[record.name.value] = record

    def find(self, name: str) -> Optional[Record]:
        return self.data.get(name)

    def delete(self, name: str) -> None:
        if name in self.data:
            del self.data[name]
        else:
            raise KeyError("Contact not found.")

    def search(self, query: str) -> list[Record]:
        query_lower = query.lower()
        results: list[Record] = []

        for record in self.data.values():
            if query_lower in record.name.value.lower():
                results.append(record)
                continue

            if record.email and query_lower in record.email.value.lower():
                results.append(record)
                continue

            if record.address and query_lower in record.address.value.lower():
                results.append(record)
                continue

            if any(query_lower in phone.value for phone in record.phones):
                results.append(record)

        return results

    def edit_record(
        self,
        current_name: str,
        new_name: Optional[str] = None,
        new_email: Optional[str] = None,
        new_address: Optional[str] = None,
        new_birthday: Optional[str] = None,
    ) -> None:
        record = self.find(current_name)
        if record is None:
            raise ValueError("Contact not found.")

        old_key = record.name.value

        if new_name:
            record.edit_name(new_name)

        if new_email:
            record.add_email(new_email)

        if new_address:
            record.add_address(new_address)

        if new_birthday:
            record.add_birthday(new_birthday)

        if new_name and old_key != new_name:
            del self.data[old_key]
            self.data[record.name.value] = record

    def get_upcoming_birthdays(self, days: int = 7) -> list[str]:
        today = date.today()
        upcoming_birthdays: list[str] = []

        for record in self.data.values():
            if record.birthday is None:
                continue

            birthday_this_year = get_birthday_for_year(record.birthday.date, today.year)

            if birthday_this_year < today:
                birthday_this_year = get_birthday_for_year(
                    record.birthday.date,
                    today.year + 1,
                )

            delta_days = (birthday_this_year - today).days

            if 0 <= delta_days <= days:
                upcoming_birthdays.append(
                    f"{record.name.value}: {birthday_this_year.strftime('%d.%m.%Y')}"
                )

        return upcoming_birthdays


@dataclass
class Note:
    text: str
    tags: list[str] = field(default_factory=list)

    def __str__(self) -> str:
        tags_str = ", ".join(self.tags) if self.tags else "No tags"
        return f"Note: {self.text} | Tags: {tags_str}"


class NoteBook:
    def __init__(self) -> None:
        self.notes: list[Note] = []

    def add_note(self, text: str, tags: Optional[list[str]] = None) -> None:
        self.notes.append(Note(text=text, tags=tags or []))

    def find_by_text(self, keyword: str) -> list[Note]:
        keyword_lower = keyword.lower()
        return [note for note in self.notes if keyword_lower in note.text.lower()]

    def find_by_tag(self, tag: str) -> list[Note]:
        tag_lower = tag.lower()
        return [note for note in self.notes if any(tag_lower == item.lower() for item in note.tags)]

    def sort_by_tags(self) -> list[Note]:
        return sorted(self.notes, key=lambda note: ", ".join(note.tags).lower())

    def edit_note(self, index: int, new_text: str, new_tags: Optional[list[str]] = None) -> None:
        if index < 0 or index >= len(self.notes):
            raise IndexError("Invalid note index.")

        self.notes[index].text = new_text
        if new_tags is not None:
            self.notes[index].tags = new_tags

    def delete_note(self, index: int) -> None:
        if index < 0 or index >= len(self.notes):
            raise IndexError("Invalid note index.")

        del self.notes[index]

    def show_all(self) -> list[Note]:
        return self.notes