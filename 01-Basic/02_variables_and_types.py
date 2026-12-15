"""Core built-in data types and runtime type inspection."""

name = "Farhan Ahmed"
role = "Senior Software Engineer"
experience_years = 11
rating = 4.9
complex_num = 3 + 4j

is_senior = True
middle_name = None

tech_stack = ["Python", "SQL", "Docker", "REST APIs", "Python"]
career_milestone = ("Senior Software Engineer", 11, "2015-2026")
years_range = range(1, 12)

certifications = {"Cloud", "Architecture", "Security", "Cloud"}
core_pillars = frozenset(["OOP", "SOLID", "Clean Architecture"])

engineer_profile = {
    "name": name,
    "role": role,
    "experience": experience_years,
    "skills": tech_stack,
}

raw_token = b"Bearer_Token_11YRS"
mutable_buffer = bytearray(b"ABC")

print(f"Hi, my name is {name}. I am a {role} with {experience_years} years of experience.\n")

all_variables = [
    name, experience_years, rating, complex_num,
    is_senior, middle_name,
    tech_stack, career_milestone, years_range,
    certifications, core_pillars,
    engineer_profile,
    raw_token, mutable_buffer,
]

print(f"{'TYPE':<15} | {'VALUE'}")
print("-" * 65)
for item in all_variables:
    print(f"{type(item).__name__:<15} | {item!r}")
