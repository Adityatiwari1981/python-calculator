import os

history_file = "History.txt"

def show_history():
    try:
        file = open(history_file, "r")
        lines = file.readlines()
        if len(lines) == 0:
            print("No records found. Your history will appear here once you start using the service.")
        else:
            for line in reversed(lines):
                print(line.strip())
        file.close()
    except FileNotFoundError:
        print("Unable to load history right now. Please try again later.")

def clear_history():
    if not os.path.exists(history_file):
        print("No history found to clear.")
        return

    file = open(history_file, "r")
    lines = file.readlines()
    file.close()

    if len(lines) == 0:
        print("No history found to clear.")
    else:
        file = open(history_file, "w")
        file.close()
        print("Your history has been cleared.")

def save_to_history(eqn, res):
    file = open(history_file, "a")
    file.write(eqn + "=" + str(res) + "\n")
    file.close()

def calculation(user_input):
    user_input = user_input.replace(" ", "")

    for op in ["+", "-", "*", "x", "/"]:
        if op in user_input:
            parts = user_input.split(op)
            if len(parts) != 2:
                print("Invalid input")
                return

            num1 = float(parts[0])
            num2 = float(parts[1])

            if op == "+":
                res = num1 + num2
            elif op == "-":
                res = num1 - num2
            elif op == "*" or op == "x":
                res = num1 * num2
            elif op == "/":
                if num2 == 0:
                    print("Division by zero not possible")
                    return
                res = num1 / num2

            if int(res) == res:
                res = int(res)

            print("Result:", res)
            save_to_history(user_input, res)
            return

    print("Invalid operator")

def main():
    print("Simple Calculator (? = history, - = clear, q = exit)")
    while True:
        user_input = input("Enter calculation or command: ")
        if user_input.lower() == "history" or user_input == "?":
            show_history()
        elif user_input.lower() == "clear" or user_input == "-":
            clear_history()
        elif user_input.lower() == "exit" or user_input == "q":
            print("Exiting")
            break
        else:
            calculation(user_input)
main()