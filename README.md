# Python to GenAI & Agents (`python-to-genai-agents`)

A structured, hands-on learning repository progressing from core Python fundamentals to production **FastAPI** backends, **Generative AI / RAG** pipelines, and autonomous **Agentic AI** systems—built from scratch with zero framework bloat.

## Project Structure

```text
python-to-genai-agents/
├── 01-Basic/                   # Core syntax, types, control flow, collections, functions, file I/O, venv
├── 02-Intermediate/            # OOP, dataclasses, modules, file I/O, JSON, generators, regex
├── 03-Advanced/                # Decorators, context managers, async/await, concurrency, testing, Pydantic
├── 04-Code-Challenge/          # Capstone projects combining concepts from each Python tier
├── 05-FastAPI/                 # Routing, Pydantic models, CRUD API, Depends(), auth, SSE streaming
├── 06-Generative-AI-and-RAG/   # Prompts, structured outputs, memory RAG, real vector embeddings RAG
├── 07-Agentic-AI/              # Tool calling, ReAct self-correcting loops, SQLite memory, FastAPI agent
├── .env.example                # Environment variable template for Local Ollama & OpenAI-compatible APIs
├── .gitignore                  # Excludes .env, .venv, *.db, and __pycache__ from Git
├── requirements.txt            # Third-party dependencies
└── README.md                   # Complete study guide & progress tracker
```

---

## Environment & Tools Setup

### 1. Core Tools
* **Python 3.13+** — Installed locally and accessible via the `py` launcher.
* **Ollama** — Local LLM & embedding runtime (`llama3.2` and `nomic-embed-text`).
* **VS Code** — Recommended with **Python** (`ms-python.python`), **Pylance** (`ms-python.vscode-pylance`), and **Ruff** (`charliermarsh.ruff`).

### 2. Virtual Environment (`.venv`) & Packages
All scripts in `01-Basic` and `02-Intermediate` use Python's **built-in standard library**. For `03-Advanced`, `05-FastAPI`, `06-Generative-AI-and-RAG`, and `07-Agentic-AI`, set up your virtual environment:

```powershell
# 1. Create & activate virtual environment (PowerShell)
py -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Install all project dependencies
pip install -r requirements.txt
```

### 3. AI Provider Configuration (`.env`)
Copy `.env.example` to `.env` in the root folder. By default, all AI scripts run **100% locally via Ollama**, and can switch to **OpenAI, Groq, or OpenRouter** simply by updating `.env`:

```powershell
copy .env.example .env
ollama pull llama3.2
ollama pull nomic-embed-text
```

---

## 01-Basic (Core Fundamentals)

- [x] `01_hello_world.py`
- [x] `02_variables_and_types.py`
- [x] `03_type_casting_and_input.py`
- [x] `04_operators.py`
- [x] `05_strings.py`
- [x] `06_conditions_and_if.py`
- [x] `07_while_loops.py`
- [x] `08_for_loops.py`
- [x] `09_lists.py`
- [x] `10_tuples_and_sets.py`
- [x] `11_dictionaries.py`
- [x] `12_functions.py`
- [x] `13_error_handling.py`
- [x] `14_file_handling.py`
- [x] `15_modules_imports.py`
- [x] `16_pip_venv.py`

### 1. Syntax & Program Output (`01_hello_world.py`)
* **Definition:** Syntax is the set of rules that defines how a Python program is written and interpreted.
* **Explanation:** Python uses **indentation (4 spaces)** instead of curly braces `{}` to define code blocks and line breaks instead of semicolons `;` to end statements. `print()` outputs text to the console.
* **Syntax Example:**
```python
# Single-line comment
print("Hello", "World", sep=" - ", end="!\n")  # Output: Hello - World!
```

### 2. Variables, Data Types & Casting (`02_variables_and_types.py`, `03_type_casting_and_input.py`)
* **Definition:** A variable is a named reference to a value in memory. Data types classify what kind of data a variable holds, and casting converts one type into another.
* **Explanation:** Python is **dynamically typed**—types are inferred automatically at runtime. Use `snake_case` for variable names. `input()` always returns a `str`, so numeric input must be cast with `int()` or `float()`.
* **Syntax Example:**
```python
name = "Farhan Ahmed"    # str
experience = 11          # int
rating = 4.9             # float
is_senior = True         # bool
empty_val = None         # NoneType

# Type Casting
years = int("11")        # str -> int
print(type(years))       # <class 'int'>
```

### 3. Operators (`04_operators.py`)
* **Definition:** Operators are symbols or keywords that perform math, comparisons, or logical checks on values and variables.
* **Explanation:** Standard division `/` always returns a `float`, whereas floor division `//` drops the decimal remainder. Use `==` to compare values and `is` to check object identity in memory (most commonly `is None`).
* **Syntax Example:**
```python
a, b = 17, 5
print(a // b, a % b, 2 ** 3)         # Floor div: 3, Remainder: 2, Power: 8
print(a > 10 and b < 10)             # Logical AND -> True
print("py" in "python")              # Membership -> True
if (n := len("Farhan")) > 5:         # Walrus operator assigns & evaluates
    print(f"Length is {n}")
```

### 4. Built-in Data Structures & Strings (`05_strings.py`, `09_lists.py`, `10_tuples_and_sets.py`, `11_dictionaries.py`)
* **Definition:** Data structures organize and store collections of data in memory.
* **Explanation:**
  * **`str` (String):** Immutable text sequence supporting slicing `[start:stop:step]` and f-strings.
  * **`list`:** Ordered, mutable sequence allowing duplicates (`[1, 2, 3]`).
  * **`tuple`:** Ordered, **immutable** sequence (`("Farhan", 11)`), ideal for fixed records and unpacking.
  * **`set`:** Unordered collection of **unique** items (`{"a", "b"}`) supporting union `|` and intersection `&`.
  * **`dict` (Dictionary):** Mutable key-value mapping (`{"key": "value"}`) with safe lookups via `.get()`.
* **Syntax Example:**
```python
text = "Python"
print(text[::-1])                                  # Slicing reverse -> 'nohtyP'

nums = [1, 2, 3, 4]
evens = [n for n in nums if n % 2 == 0]            # List comprehension -> [2, 4]

profile = {"name": "Farhan", "exp": 11}
print(profile.get("city", "Not specified"))        # Safe lookup without KeyError
```

### 5. Control Flow: Conditionals & Loops (`06_conditions_and_if.py`, `07_while_loops.py`, `08_for_loops.py`)
* **Definition:** Control flow statements control the order in which instructions execute based on conditions or repetition rules.
* **Explanation:** `if / elif / else` branches execution based on boolean conditions, while `match / case` handles structural pattern matching. `for` loops iterate directly over sequences (pair with `enumerate()` for index + value), and `while` loops repeat while a condition remains `True`.
* **Syntax Example:**
```python
exp = 11
level = "Senior" if exp >= 5 else "Junior"

skills = ["Python", "SQL", "Docker"]
for idx, skill in enumerate(skills, start=1):
    if skill == "SQL":
        continue
    print(f"{idx}. {skill}")
```

### 6. Functions & Error Handling (`12_functions.py`, `13_error_handling.py`)
* **Definition:** A function is a reusable block of code that performs a specific task. Error handling catches runtime exceptions so programs recover cleanly instead of crashing.
* **Explanation:** Functions are defined with `def` and support default arguments, `*args`, `**kwargs`, and `lambda` expressions. Exceptions are handled with `try / except / else / finally` and raised with `raise`.
* **Syntax Example:**
```python
def divide(a: float, b: float = 1.0) -> float:
    if b == 0:
        raise ValueError("Divisor cannot be zero.")
    return a / b

try:
    print(divide(10, 0))
except ValueError as err:
    print(f"Handled error: {err}")
finally:
    print("Execution finished.")
```

### 7. Basic File Handling, Modules & Virtual Environments (`14_file_handling.py`, `15_modules_imports.py`, `16_pip_venv.py`)
* **Definition:** File handling reads and writes persistent text/JSON files, modules share code across scripts, and `.venv`/`pip` isolate third-party dependencies per project.
* **Explanation:** Always use `with open(...)` to ensure files close cleanly. Guard runnable script code with `if __name__ == "__main__":` and manage project packages via `python -m venv .venv` and `requirements.txt`.
* **Syntax Example:**
```python
import json
from pathlib import Path

Path("data.json").write_text(json.dumps({"status": "ok"}), encoding="utf-8")
loaded = json.loads(Path("data.json").read_text(encoding="utf-8"))
```

---
## 02-Intermediate (OOP, Modules & Data Handling)

- [x] `01_classes_and_oop.py`
- [x] `02_inheritance_and_polymorphism.py`
- [x] `03_dataclasses_and_enums.py`
- [x] `04_modules_and_packages.py`
- [x] `05_file_io_and_pathlib.py`
- [x] `06_json_and_datetime.py`
- [x] `07_iterators_and_generators.py`
- [x] `08_regex.py`

### 1. Object-Oriented Programming (`01_classes_and_oop.py`, `02_inheritance_and_polymorphism.py`)
* **Definition:** OOP models entities by bundling data (attributes) and behavior (methods) into reusable blueprints called **classes**.
* **Explanation:** `__init__` initializes new instances, and `self` references the current object. Child classes inherit from parent classes, reuse parent behavior with `super()`, and customize formatting using dunder methods (`__str__`, `__repr__`).
* **Syntax Example:**
```python
class Engineer:
    def __init__(self, name: str, years: int):
        self.name = name
        self.years = years

    def __str__(self) -> str:
        return f"{self.name} ({self.years} yrs)"
```

### 2. Dataclasses, Enums & Type Hints (`03_dataclasses_and_enums.py`)
* **Definition:** `@dataclass` auto-generates boilerplate methods for data-holding classes, `Enum` defines fixed sets of named constants, and type hints document expected data types.
* **Explanation:** Pairing `@dataclass` with `Enum` keeps data models clean, readable, and free from invalid string typos.
* **Syntax Example:**
```python
from dataclasses import dataclass
from enum import Enum

class Role(Enum):
    JUNIOR = "junior"
    SENIOR = "senior"

@dataclass
class Profile:
    name: str
    role: Role
```

### 3. Modules, Packages & Collections (`04_modules_and_packages.py`)
* **Definition:** A module is a single `.py` file; a package is a folder of modules containing `__init__.py`.
* **Explanation:** Use `import ... as ...` for aliases, `__all__` to control wildcard exports, and `collections.Counter` to tally frequencies cleanly.
* **Syntax Example:**
```python
from collections import Counter

counts = Counter(["Python", "SQL", "Python"])
print(counts.most_common(1))  # [('Python', 2)]
```

### 4. File I/O, CSV, JSON & Datetime (`05_file_io_and_pathlib.py`, `06_json_and_datetime.py`)
* **Definition:** `pathlib` handles cross-platform file paths, `csv` processes tabular spreadsheets, `json` serializes structured data, and `datetime` manages timezone-aware timestamps.
* **Explanation:** Use `timezone.utc` and `.isoformat()` when saving timestamps into JSON logs or APIs.
* **Syntax Example:**
```python
import json
from pathlib import Path
from datetime import datetime, timezone

data = {"user": "Farhan", "timestamp": datetime.now(timezone.utc).isoformat()}
Path("log.json").write_text(json.dumps(data, indent=2), encoding="utf-8")
```

### 5. Iterators, Generators & Regex (`07_iterators_and_generators.py`, `08_regex.py`)
* **Definition:** Generators produce values lazily one at a time using `yield`. Regular expressions (`re`) match, extract, and replace text patterns.
* **Explanation:** Generators compute items on demand without loading entire datasets into RAM, making them ideal for large streams.
* **Syntax Example:**
```python
import re

def count_up_to(limit: int):
    for n in range(1, limit + 1):
        yield n

emails = re.findall(r"[\w.-]+@[\w.-]+\.\w+", "Contact: farhan@example.com")
```

---

## 03-Advanced (Production & Modern Python)

- [x] `01_decorators.py`
- [x] `02_context_managers.py`
- [x] `03_async_and_await.py`
- [x] `04_concurrency_and_parallelism.py`
- [x] `05_unit_testing.py`
- [x] `06_rest_apis_and_pydantic.py`

### 1. Decorators & Context Managers (`01_decorators.py`, `02_context_managers.py`)
* **Definition:** A decorator wraps a function to extend its behavior without modifying its source code. A context manager guarantees setup and cleanup logic around a `with` block.
* **Explanation:** Always use `@functools.wraps` inside custom decorators to preserve function metadata, and `@contextlib.contextmanager` for lightweight setup/teardown blocks.
* **Syntax Example:**
```python
from functools import wraps
from contextlib import contextmanager

def log_call(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

@contextmanager
def session():
    print("Start")
    try:
        yield
    finally:
        print("Cleanup")
```

### 2. Async/Await & Concurrency (`03_async_and_await.py`, `04_concurrency_and_parallelism.py`)
* **Definition:** `async`/`await` enables non-blocking cooperative multitasking, threads handle concurrent I/O-bound work, and processes run CPU-bound tasks across multiple cores.
* **Explanation:** Use `asyncio.gather()` to run multiple network coroutines concurrently, `ThreadPoolExecutor` for blocking I/O, and `ProcessPoolExecutor` for heavy computation.
* **Syntax Example:**
```python
import asyncio

async def fetch(name: str) -> str:
    await asyncio.sleep(0.5)
    return f"{name} ready"

async def main():
    results = await asyncio.gather(fetch("Users"), fetch("Orders"))
    print(results)
```

### 3. Unit Testing, APIs & Pydantic (`05_unit_testing.py`, `06_rest_apis_and_pydantic.py`)
* **Definition:** Unit testing verifies code behavior automatically (`unittest`), `requests` interacts with REST APIs, and `pydantic` enforces strict runtime data validation.
* **Explanation:** Testing edge cases prevents regressions, while Pydantic `BaseModel` and `TypeAdapter` schemas parse and validate untrusted external JSON payloads automatically.
* **Syntax Example:**
```python
import unittest
from pydantic import BaseModel

class UserSchema(BaseModel):
    id: int
    name: str

class TestMath(unittest.TestCase):
    def test_add(self):
        self.assertEqual(2 + 2, 4)
```

---

## 04-Code-Challenge (Capstone Projects)

- [x] `01_basic_capstone.py` — Expense Tracker with JSON persistence, sets, loops, and exception handling
- [x] `02_intermediate_capstone.py` — Task & Log Analyzer using `@dataclass`, `Enum`, generators (`yield`), and regex validation
- [x] `03_advanced_capstone.py` — Async Invoice Pipeline combining decorators, context managers, `asyncio.gather()`, `logging`, `lru_cache`, and `unittest`

---

## 05-FastAPI (Modern Web APIs)

- [x] `01_hello_fastapi.py`
- [x] `02_pydantic_models.py`
- [x] `03_crud_api.py`
- [x] `04_async_and_dependencies.py`
- [x] `05_error_handling_auth.py`
- [x] `06_streaming_responses.py`
- [x] `07_companies_api.py`

### 1. Routing, Pydantic Models & CRUD (`01_hello_fastapi.py` – `03_crud_api.py`, `07_companies_api.py`)
* **Definition:** FastAPI builds high-performance REST APIs with automatic OpenAPI/Swagger documentation (`/docs`) powered by Python type hints and Pydantic v2.
* **Explanation:** Separate input schemas (`UserCreate`) from output schemas (`UserResponse`) via `response_model` to prevent sensitive fields (like passwords) from leaking in API responses, and use `Query()` parameters for filtering collections.
* **Syntax Example:**
```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    name: str

@app.post("/items", status_code=201)
def create_item(item: Item) -> Item:
    return item
```

### 2. Dependencies, Auth & Token Streaming (`04_async_and_dependencies.py` – `06_streaming_responses.py`)
* **Definition:** `Depends()` injects reusable logic (pagination, API key verification) into routes, while `StreamingResponse` yields tokens incrementally for real-time AI chat UIs.
* **Explanation:** Pair `Annotated[dict, Depends(...)]` with `async def` routes and Server-Sent Events (`text/event-stream`) for production AI backends.

---

## 06-Generative-AI-and-RAG (LLMs & Knowledge Retrieval)

- [x] `01_llm_basics_and_prompts.py`
- [x] `02_structured_outputs.py`
- [x] `03_embeddings_and_rag.py`
- [x] `04_real_vector_rag.py`

### 1. Prompts & Strict Structured Outputs (`01_llm_basics_and_prompts.py`, `02_structured_outputs.py`)
* **Definition:** Prompts guide LLM behavior via `system` and `user` roles, while Structured Outputs force the model to return JSON strictly validated against a Pydantic `BaseModel`.
* **Explanation:** Using `client.beta.chat.completions.parse(..., response_format=Schema)` eliminates brittle regex parsing and guarantees strongly typed responses.

### 2. Retrieval-Augmented Generation (`03_embeddings_and_rag.py`, `04_real_vector_rag.py`)
* **Definition:** RAG retrieves relevant context from private documents before asking the LLM to answer, grounding responses in factual data without retraining.
* **Explanation:** Text chunks are converted into dense numerical vectors via `client.embeddings.create()` and ranked using **cosine similarity** to find semantically matching context even when exact keywords differ.

---

## 07-Agentic-AI (Autonomous Tool-Using Systems)

- [x] `01_tool_calling.py`
- [x] `02_agent_loop_react.py`
- [x] `03_agent_memory.py`
- [x] `04_fastapi_agent_server.py`

### 1. Function Calling & ReAct Agent Loops (`01_tool_calling.py`, `02_agent_loop_react.py`)
* **Definition:** Tool calling lets an LLM invoke external Python functions/APIs, while a **ReAct (Think → Act → Observe)** loop enables multi-step planning and self-correction when errors occur.
* **Explanation:** Tool outputs and caught exceptions are appended back into `messages` with `role="tool"`, allowing the agent to reason iteratively until it reaches a final answer.

### 2. Persistent Memory & Production Agent API (`03_agent_memory.py`, `04_fastapi_agent_server.py`)
* **Definition:** Persistent memory stores conversation history across sessions (using SQLite), and wrapping the agent in FastAPI exposes it as a validated REST service.
* **Explanation:** Combining sliding-window SQLite history with Pydantic request/response schemas turns a local script into a deployable microservice.
