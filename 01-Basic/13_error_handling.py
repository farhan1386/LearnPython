"""Exception handling with try/except/else/finally and raising custom errors."""


def divide(a: int, b: int) -> None:
    try:
        result = a / b
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")
    except TypeError:
        print("Error: Please use numbers only.")
    else:
        print(f"{a} / {b} = {result}")
    finally:
        print("Check complete.")


def check_age(age: int) -> None:
    if age < 0:
        raise ValueError("Age cannot be negative.")
    print(f"Valid age: {age}")


if __name__ == "__main__":
    divide(10, 2)
    divide(10, 0)

    try:
        check_age(-5)
    except ValueError as err:
        print(f"Caught error: {err}")