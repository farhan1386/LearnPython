"""String indexing, slicing, immutable transformations, f-strings, and raw paths."""

first_name = "Farhan"
last_name = "Ahmed"

bio = """Senior Software Engineer
11 Years of Experience
Focused on Backend & AI Systems"""
print(bio)

role = "Senior Software Engineer"
print(f"Length: {len(role)} | First: {role[0]} | Last: {role[-1]}")
print(f"Contains 'Software': {'Software' in role}")
print(f"Missing 'Junior':    {'Junior' not in role}")

text = "Python Programming"
print(f"First 6 [0:6]: {text[0:6]}")
print(f"From 7 [7:]:   {text[7:]}")
print(f"Last 4 [-4:]:  {text[-4:]}")
print(f"Reversed:      {text[::-1]}")

raw_input = "   farhan ahmed   "
print(f"strip():   '{raw_input.strip()}'")
print(f"upper():   '{raw_input.strip().upper()}'")
print(f"title():   '{raw_input.strip().title()}'")
print(f"replace(): '{raw_input.strip().replace('ahmed', 'khan').title()}'")

csv_skills = "Python,SQL,Docker,APIs"
skill_list = csv_skills.split(",")
print(f"split: {skill_list} | join: {' | '.join(skill_list)}")

experience = 11
rating = 4.956
salary = 150000
print(f"Engineer: {first_name} {last_name} ({experience} yrs)")
print(f"Rounded:  {rating:.2f} | Formatted: {salary:,} | Debug: {experience=}")

print("Line 1\nLine 2\t(Indented)")
print('He said, "Python is clean!"')

windows_path = r"C:\Users\Farhan Ahmed\python-to-genai-agents\01-Basic"
print(f"Raw Windows Path: {windows_path}")

code = "PY315"
filename = "05_strings.py"
print(f"startswith: {filename.startswith('05_')} | endswith: {filename.endswith('.py')}")
print(f"isalnum:    {code.isalnum()} | isdigit: {'12345'.isdigit()}")