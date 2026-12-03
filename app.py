from sys import exit

import re


def expression(expression: str) -> float:
    if "=" in expression:
        expression = expression.split("=", 1)[0]

    expression = expression.strip()
    if not expression:
        raise ValueError("Empty expression")

    if not re.fullmatch(r"[0-9+\-*/().\s]+", expression):
        raise ValueError("Invalid characters in expression")

    return float(eval(expression, {"__builtins__": {}}, {}))


def main() -> None:
    try:
        user_input = input("Enter expression: ").strip()
        if user_input == "exit":
            print("Thank you for using the calculator!")
            exit(0)

        result = expression(user_input)
        print("\nResult:", result)

    except KeyboardInterrupt:
        print("\nType 'exit' to exit\n")

    except Exception as error:
        print("Error:", error)


if __name__ == "__main__":
    print("Type 'exit' to exit")
    while True:
        main()
