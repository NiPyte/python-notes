from datetime import datetime


YES_NO = ["yes", "no"]


def wrong_value_message():
    print("You entered wrong value. Try again.")


def enter_note() -> str:
    while True:
        note = input("Enter the note:\n")
        if note:
            return note
        print("Your note is empty. Try again.")


def note_to_file(note: str, file_name: str):
    with open(f"{file_name}.txt", 'a') as file:
        file.write(f"{datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")} {note}\n")


def read_previous_notes(file_name: str) -> None:
    print("Previous notes:")
    try:
        with open(f"{file_name}.txt", 'r') as file:
            notes = file.read()
    except FileNotFoundError:
        print("No previous notes found!")
    else:
        print(f"{notes}")


def enter_file_name() -> str:
    while True:
        file_name = input("Enter the name of the file for writing notes:\n")
        if file_name:
            break
        print("The name of the file cannot be empty!")
    return file_name


def main():
    while True:
        file_name = enter_file_name()
        while True:
            read_previous_notes(file_name)
            note = enter_note()
            note_to_file(note, file_name)
            while True:
                another_note = input("Make another note? (yes/no)\n").strip().lower()
                if another_note in YES_NO:
                    break
                wrong_value_message()
            if another_note == "no":
                break
        while True:
            another_file = input("Choose another file for notes to write? (yes/no)\n")
            if another_file in YES_NO:
                break
            wrong_value_message()
        if another_file == "no":
            break
    print("Goodbye!")


if __name__ == "__main__":
    main()