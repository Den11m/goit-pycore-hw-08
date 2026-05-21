import pickle

from address_book import AddressBook
from handlers import (
    add_birthday,
    add_contact,
    change_contact,
    show_all,
    show_birthday,
    show_phone,
    upcoming_birthdays,
)


COMMANDS = {
    "add": add_contact,
    "change": change_contact,
    "phone": show_phone,
    "all": show_all,
    "add-birthday": add_birthday,
    "show-birthday": show_birthday,
    "birthdays": upcoming_birthdays,
}

EXIT_COMMANDS = {"close", "exit"}


def parse_input(user_input: str) -> tuple[str, list[str]]:
    parts = user_input.strip().split()
    if not parts:
        return "", []
    cmd, *args = parts
    return cmd.lower(), args


def save_data(book: AddressBook, filename: str = "addressbook.pkl") -> None:
    with open(filename, "wb") as f:
        pickle.dump(book, f)


def load_data(filename: str = "addressbook.pkl") -> AddressBook:
    try:
        with open(filename, "rb") as f:
            return pickle.load(f)
    except FileNotFoundError:
        return AddressBook()


def main() -> None:
    book = load_data()
    print("Welcome to the assistant bot!")
    while True:
        try:
            user_input = input("Enter a command: ")
        except (EOFError, KeyboardInterrupt):
            save_data(book)
            print("\nGood bye!")
            break

        command, args = parse_input(user_input)

        if not command:
            continue
        if command in EXIT_COMMANDS:
            save_data(book)
            print("Good bye!")
            break
        if command == "hello":
            print("How can I help you?")
            continue

        handler = COMMANDS.get(command)
        if handler is None:
            print("Invalid command.")
            continue

        print(handler(args, book))


if __name__ == "__main__":
    main()
