"""Conditional branching, chained comparisons, truthiness, ternary, and match/case."""

experience_years = 11

if experience_years > 10:
    level = "Staff / Principal Engineer"
elif experience_years >= 5:
    level = "Senior Engineer"
elif experience_years >= 2:
    level = "Mid-Level Engineer"
else:
    level = "Junior Engineer"

print(f"Experience: {experience_years} years -> Level: {level}")

is_active = True
has_cloud_cert = False
rating = 4.9

if is_active and (rating >= 4.5 or has_cloud_cert):
    print("Eligible for Tech Lead promotion.")

if not has_cloud_cert:
    print("Reminder: Cloud certification is optional but recommended.")

if 5.0 >= rating >= 4.0:
    print(f"Rating {rating} is in the top tier (4.0 to 5.0).")

skills = ["Python", "SQL", "Docker", "APIs"]
if "Python" in skills:
    print("Python skill verified.")
if "Java" not in skills:
    print("Java is not listed in current skills.")

middle_name = None
nickname = ""

if middle_name is None:
    print("No middle name provided.")
if not nickname:
    print("Nickname is empty.")

status = "Senior" if experience_years >= 5 else "Junior"
print(f"Quick status check: {status}")

department = "Engineering"
if department == "Engineering" and experience_years >= 10:
    print("Department: Engineering (10+ years club)")

http_status = 200
match http_status:
    case 200:
        print("Status 200: OK")
    case 400 | 404:
        print("Client Error")
    case 500:
        print("Server Error")
    case _:
        print("Unknown Status")