HISTORY_FILE = "history.txt"


def show_history():
    try:
        with open(HISTORY_FILE, "r") as file:
            lines = file.readlines()

        if len(lines) == 0:
            print("NO HISTORY FOUND")
        else:
            for line in reversed(lines):
                print(line.strip())

    except FileNotFoundError:
        print("NO HISTORY FILE FOUND")


def clear_history():
    open(HISTORY_FILE, "w").close()
    print("HISTORY CLEARED")


def save_to_history(equation, result):
    with open(HISTORY_FILE, "a") as file:
        file.write(equation + " = " + str(result) + "\n")


def calculate(user_input):
    try:
        result = eval(user_input)

        if int(result) == result:
            result = int(result)

        print("Result:", result)
        save_to_history(user_input, result)

    except ZeroDivisionError:
        print("CAN'T DIVIDE BY ZERO")

    except:
        print("INVALID INPUT")


def main():
    print("=== ADVANCED CALCULATOR ===")
    print("Commands: history | clear | exit")
    print("Example: 2 + 3 * 4 - 5")

    while True:
        user_input = input("Enter calculation: ")

        if user_input == "exit":
            print("GOODBYE")
            break

        elif user_input == "history":
            show_history()

        elif user_input == "clear":
            clear_history()

        else:
            calculate(user_input)


main()