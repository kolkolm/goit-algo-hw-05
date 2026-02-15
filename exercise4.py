def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args


def deco_add_contact(func):
    def inner(*args, **kwargs):
        try:
            if len(args[0]) != 2:
                raise ValueError
            if args[0][0] in list(args[1]):
                return "Such contact already exists"
            return func(*args, **kwargs)
        except ValueError:
            return "Please specify the required number of arguments."

    return inner

@deco_add_contact
def add_contact(args, contacts):
    name, phone = args
    contacts[name] = phone
    return "Contact added."


def deco_change_phone(func):
    def inner(*args, **kwargs):
        try:
            if len(args[0]) != 2:
                raise ValueError
            if args[0][0] not in args[1]:
                return "There is no such contact."
            if args[0][1] == args[1][args[0][0]]:
                return "The number already matches the contact number."
            return func(*args, **kwargs)
        except ValueError:
            return "Please specify the required number of arguments."
    return inner

@deco_change_phone
def change_phone(args, contacts):
    name, phone = args
    contacts[name] = phone
    return "Contact changed."


def deco_print_phone(func):
    def inner(*args, **kwargs):
        try:
            if len(args[0]) != 1:
                raise IndexError
            return func(*args, **kwargs)
        except IndexError:
            return "Please specify the required number of arguments."
        except KeyError:
            return "Such a phone does not exist."
    return inner

@deco_print_phone
def print_phone(args, contacts):
    return f"Phone: {contacts[args[0]]}"


def deco_all_contact(func):
    def inner(*args, **kwargs):
        try:
            if args[0] == {}:
                return "The list is empty"
            return func(*args, **kwargs)
        except ValueError:
            return "Please specify the required number of arguments."
    return inner

@deco_all_contact
def all_contact(contacts):
    all_list = []
    for key,value in contacts.items():
        all_list.append(f"Name: {key} phone: {value}")
    return "\n".join(all_list)


def main():
    contacts = {}
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_phone(args, contacts))
        elif command == "phone":
            print(print_phone(args, contacts))
        elif command == "all":
            print(all_contact(contacts))
        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()
