"""Expense tracker combining lists, dicts, sets, loops, error handling, and JSON storage."""

import json
from pathlib import Path

DATA_FILE = Path("expenses.json")


def add_expense(expenses: list[dict], title: str, amount: float, category: str) -> None:
    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")
    expenses.append({"title": title, "amount": amount, "category": category})


def save_expenses(expenses: list[dict]) -> None:
    with open(DATA_FILE, mode="w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=2)


def load_expenses() -> list[dict]:
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE, mode="r", encoding="utf-8") as file:
        return json.load(file)


def show_summary(expenses: list[dict]) -> None:
    total = sum(item["amount"] for item in expenses)
    categories = {item["category"] for item in expenses}

    print("--- Expense Summary ---")
    for idx, item in enumerate(expenses, start=1):
        print(f"{idx}. {item['title']} ({item['category']}): Rs {item['amount']:.2f}")

    print(f"\nUnique Categories: {categories}")
    print(f"Total Spent:       Rs {total:.2f}")


if __name__ == "__main__":
    my_expenses: list[dict] = []

    try:
        add_expense(my_expenses, "Cloud Server", 1200.0, "Hosting")
        add_expense(my_expenses, "Python Book", 450.0, "Learning")
        add_expense(my_expenses, "Domain Name", 850.0, "Hosting")
        save_expenses(my_expenses)

        loaded = load_expenses()
        show_summary(loaded)
    except ValueError as err:
        print(f"Input error: {err}")
    finally:
        DATA_FILE.unlink(missing_ok=True)