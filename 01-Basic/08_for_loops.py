"""For loops, range(), break/continue, nested loops, enumerate(), and zip()."""

skills = ["Python", "SQL", "Docker", "REST APIs"]

for skill in skills:
    print(f"Skill: {skill}")

for char in "Python":
    print(char, end=" ")
print()

for skill in skills:
    if skill == "SQL":
        continue
    if skill == "REST APIs":
        print("Reached REST APIs -> stopping loop with break.")
        break
    print(f"Active skill: {skill}")

for num in range(1, 10, 2):
    print(f"Odd number: {num}")

for year in range(1, 4):
    print(f"Reviewing year {year}")
else:
    print("All yearly reviews completed successfully!")

environments = ["Dev", "Staging"]
services = ["Auth", "Billing"]
for env in environments:
    for service in services:
        print(f"Deploying {service} service to {env}")

for index, skill in enumerate(skills, start=1):
    print(f"{index}. {skill}")

years_used = [3, 8, 4, 9]
for skill, yrs in zip(skills, years_used):
    print(f"{skill}: {yrs} years")