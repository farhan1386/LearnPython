"""Immutable tuples, extended unpacking, deduplicated sets, and set algebra."""

engineer = ("Farhan Ahmed", "Senior Software Engineer", 11)
single_item = ("Python",)  # Trailing comma is required for a 1-item tuple

print(f"Engineer: {engineer} | Name: {engineer[0]} | Exp: {engineer[-1]} yrs")
print(f"Single type: {type(single_item).__name__}")

name, role, years = engineer
print(f"Unpacked -> {name} | {role} | {years} yrs")

scores = (98, 95, 89, 84, 79)
highest, second, *others = scores
print(f"Top 2: {highest}, {second} | Others: {others}")

temp_list = list(engineer)
temp_list[2] = 12
updated_engineer = tuple(temp_list)
print(f"Updated tuple: {updated_engineer}")

numbers = (1, 2, 3, 2, 4, 2)
print(f"Count of 2: {numbers.count(2)} | First index of 3: {numbers.index(3)}")

raw_tags = ["python", "api", "docker", "python", "sql", "api"]
unique_tags = set(raw_tags)
empty_set = set()  # {} creates an empty dict, not a set

unique_tags.add("redis")
unique_tags.discard("sql")
print(f"Unique tags: {unique_tags}")

backend_skills = {"Python", "SQL", "Docker", "Redis"}
devops_skills = {"Docker", "Kubernetes", "Linux", "Python"}

print(f"Union:          {backend_skills | devops_skills}")
print(f"Intersection:   {backend_skills & devops_skills}")
print(f"Difference:     {backend_skills - devops_skills}")
print(f"Symmetric Diff: {backend_skills ^ devops_skills}")