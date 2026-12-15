"""Task and log analyzer combining dataclasses, Enums, generators, regex, and pathlib."""

import re
from dataclasses import dataclass
from enum import Enum
from pathlib import Path


class Priority(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


@dataclass
class Task:
    title: str
    owner_email: str
    priority: Priority
    completed: bool = False

    def is_valid_email(self) -> bool:
        return bool(re.match(r"^[\w.-]+@[\w.-]+\.\w+$", self.owner_email))

    def mark_done(self) -> None:
        self.completed = True


def urgent_tasks(tasks: list[Task]):
    for task in tasks:
        if task.priority == Priority.HIGH and not task.completed and task.is_valid_email():
            yield task


if __name__ == "__main__":
    task_list = [
        Task("Fix login API bug", "farhan@example.com", Priority.HIGH),
        Task("Update README docs", "sara@example.com", Priority.LOW),
        Task("Deploy database backup", "invalid-email", Priority.HIGH),
    ]

    print("--- Validating Task Emails ---")
    for t in task_list:
        status = "Valid" if t.is_valid_email() else "Invalid Email"
        print(f"{t.title:<25} -> {status}")

    print("\n--- Urgent Tasks (Generator) ---")
    report_lines = []
    for urgent in urgent_tasks(task_list):
        line = f"[URGENT] {urgent.title} (Assigned to: {urgent.owner_email})"
        print(line)
        report_lines.append(line)
        urgent.mark_done()

    report_file = Path("urgent_report.txt")
    report_file.write_text("\n".join(report_lines), encoding="utf-8")
    print(f"\nSaved {len(report_lines)} urgent task(s) to {report_file.name}")
    report_file.unlink(missing_ok=True)