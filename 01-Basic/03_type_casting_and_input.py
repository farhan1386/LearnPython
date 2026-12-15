"""Implicit/explicit type casting, truthiness, and validated console input."""

years = 11
bonus_rate = 1.5
total = years + bonus_rate
print(f"Total: {total} | Type: {type(total).__name__}")

parsed_int = int("11")
parsed_float = float("4.95")
truncated_int = int(4.95)  # Truncates toward zero; does not round
years_text = str(11)

print(f"int('11'):     {parsed_int} ({type(parsed_int).__name__})")
print(f"float('4.95'): {parsed_float} ({type(parsed_float).__name__})")
print(f"int(4.95):     {truncated_int} (truncated)")
print(f"str(11):       {years_text!r} ({type(years_text).__name__})")

print(f"bool(0):       {bool(0)}")
print(f"bool(11):      {bool(11)}")
print(f"bool(''):      {bool('')}")
print(f"bool('False'): {bool('False')}")  # Non-empty strings are always truthy

skills_list = ["Python", "SQL", "Docker", "Python"]
unique_skills = set(skills_list)
locked_skills = tuple(unique_skills)
letters = list("Python")

print(f"set(list):   {unique_skills}")
print(f"tuple(set):  {locked_skills}")
print(f"list(str):   {letters}")

name = input("Enter your name: ").strip()
exp_input = input("Enter years of experience: ").strip()

try:
    exp_years = int(exp_input)
    print(f"Hello {name}! Next year you will have {exp_years + 1} years of experience.")
except ValueError:
    print(f"'{exp_input}' is not a valid whole number.")
