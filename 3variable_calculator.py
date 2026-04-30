HISTORY_FILE="history.txt"

def show_history():
    file= open(HISTORY_FILE,'r')
    lines= file.readlines()
    if len(lines) == 0:
        print("NO HISTORY FOUND")
    else:
        for line in reversed(lines):
            print(line.strip())
    file.close()


def clear_history():
    file = open(HISTORY_FILE,'w')
    file.close()
    print("HISTORY CLEARED")


def save_to_history(equation,result):
    file= open(HISTORY_FILE,'a')
    file.write(equation +" = "+ str(result) +"\n")
    file.close()


def calculate(user_input):
    parts = user_input.split()

    if len(parts) != 5:
        print("INVALID INPUT. USE FORMAT: NUMBER OPERATOR NUMBER OPERATOR NUMBER")
        print("Example: 2 + 3 + 4")
        return

    num1 = float(parts[0])
    op1  = parts[1]
    num2 = float(parts[2])
    op2  = parts[3]
    num3 = float(parts[4])

    # first operation
    if op1 == "+":
        result = num1 + num2
    elif op1 == "-":
        result = num1 - num2
    elif op1 == "*":
        result = num1 * num2
    elif op1 == "/":
        if num2 == 0:
            print("CAN'T DIVIDE BY ZERO")
            return
        result = num1 / num2
    else:
        print("INVALID OPERATOR")
        return

    # second operation
    if op2 == "+":
        result = result + num3
    elif op2 == "-":
        result = result - num3
    elif op2 == "*":
        result = result * num3
    elif op2 == "/":
        if num3 == 0:
            print("CAN'T DIVIDE BY ZERO")
            return
        result = result / num3
    else:
        print("INVALID OPERATOR")
        return

    if int(result) == result:
        result = int(result)

    print("Result:",result)
    save_to_history(user_input , result)


def main():
    print("--- SIMPLE CALCULATOR (type history , clear or exit) ---")

    while True:
        user_input= input("Enter calculation or command = ")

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