"""Class-based (__enter__/__exit__) and generator-based (@contextmanager) resource lifecycles."""

from contextlib import contextmanager


class DatabaseConnection:
    def __init__(self, db_name: str) -> None:
        self.db_name = db_name

    def __enter__(self):
        print(f"Opening connection to '{self.db_name}'...")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        print(f"Closing connection to '{self.db_name}'.")


@contextmanager
def task_step(title: str):
    print(f"\n[START] {title}")
    try:
        yield
    finally:
        print(f"[DONE]  {title}")


if __name__ == "__main__":
    with DatabaseConnection("prod_users") as db:
        print(f"Running query on {db.db_name}...")

    with task_step("Generating Monthly Report"):
        print("Fetching records...")