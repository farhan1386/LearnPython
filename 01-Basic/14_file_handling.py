"""Text and JSON file I/O using context managers and pathlib."""

import json
from pathlib import Path

note_file = Path("note.txt")
with open(note_file, mode="w", encoding="utf-8") as file:
    file.write("Hello, Python!\nStep 14: File Handling\n")

with open(note_file, mode="a", encoding="utf-8") as file:
    file.write("This line was added later.\n")

with open(note_file, mode="r", encoding="utf-8") as file:
    print(file.read().strip())

book = {"title": "Python Basics", "pages": 150}
json_file = Path("book.json")

with open(json_file, mode="w", encoding="utf-8") as file:
    json.dump(book, file, indent=2)

with open(json_file, mode="r", encoding="utf-8") as file:
    loaded_book = json.load(file)
    print(f"Loaded book: {loaded_book['title']} ({loaded_book['pages']} pages)")

note_file.unlink()
json_file.unlink()