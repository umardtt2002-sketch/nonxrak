"""Simple CLI calculator application."""


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Division by zero is not allowed.")
    return a / b


def get_number(prompt: str) -> float:
    while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print("Please enter a valid number.")


def get_operation() -> str:
    valid = {"+", "-", "*", "/"}
    while True:
        op = input("Choose operation (+, -, *, /) or 'q' to quit: ").strip()
        if op.lower() == "q":
            return "q"
        if op in valid:
            return op
        print("Please enter a valid operation.")


def calculate(a: float, b: float, op: str) -> float:
    if op == "+":
        return add(a, b)
    if op == "-":
        return subtract(a, b)
    if op == "*":
        return multiply(a, b)
    if op == "/":
        return divide(a, b)
    raise ValueError(f"Unsupported operation: {op}")


def main() -> None:
    print("Simple Python Calculator")
    while True:
        operation = get_operation()
        if operation == "q":
            print("Goodbye!")
            break
        first = get_number("Enter first number: ")
        second = get_number("Enter second number: ")
        try:
            result = calculate(first, second, operation)
        except ValueError as exc:
            print(f"Error: {exc}")
            continue
        print(f"Result: {result}")


if __name__ == "__main__":
    main()
