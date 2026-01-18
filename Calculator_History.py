HISTORY_FILE = "History.txt"

def show_history():
    file = open(HISTORY_FILE, 'r')
    lines = file.readlines()
    if len(lines) == 0:
        print("No history found.")
    else:
        for line in reversed(lines):
            print(line.strip())
    file.close()

def clear_history():
    file = open(HISTORY_FILE, 'w')
    file.close()
    print("History Cleared")

def save_to_history(equation, result):
    file = open(HISTORY_FILE, 'a')
    file.write(equation + " = " + str(result) + "\n")
    file.close()

def calculation(user_input):

    operators = ['**', '//', '+', '-', '*', '/', '%']

    for op in operators:
        if op in user_input:
            parts = user_input.split(op)
            if len(parts) != 2:
                print("Invalid Input")
                return

            num1 = float(parts[0])
            num2 = float(parts[1])

            if op == '+':
                result = num1 + num2
            elif op == '-':
                result = num1 - num2
            elif op == '*':
                result = num1 * num2
            elif op == '/':
                if num2 == 0:
                    print("Cannot divide by zero")
                    return
                result = num1 / num2
            elif op == '%':
                result = num1 % num2
            elif op == '**':
                result = num1 ** num2
            elif op == '//':
                result = num1 // num2

            if result == int(result):
                result = int(result)

            print("Result:", result)
            save_to_history(user_input, result)
            return

    print("Invalid Operator")

def main():
    print("SIMPLE CALCULATOR (history, clear, exit)")
    while True:
        user_input = input("Enter calculation: ")

        if user_input == "exit":
            print("Thank You")
            break
        elif user_input == "history":
            show_history()
        elif user_input == "clear":
            clear_history()
        else:
            calculation(user_input)

main()
