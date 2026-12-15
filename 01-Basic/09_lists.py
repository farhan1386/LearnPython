"""List indexing, slicing, mutation, sorting, shallow copying, and comprehensions."""

skills = ["Python", "SQL", "Docker", "REST APIs", "Git"]
print(f"All: {skills} | Count: {len(skills)} | First: {skills[0]} | Last: {skills[-1]}")
print(f"Slice [1:4]: {skills[1:4]}")

skills[1] = "PostgreSQL"
skills.append("Kubernetes")
skills.insert(1, "FastAPI")
skills.extend(["Redis", "Linux"])
print(f"Updated: {skills}")

skills.remove("Git")
last_removed = skills.pop()
second_removed = skills.pop(1)
del skills[0]
print(f"Popped: {last_removed!r}, {second_removed!r} | Remaining: {skills}")

scores = [88, 95, 72, 100, 91]
print(f"sorted() copy: {sorted(scores)} | Original: {scores}")

scores.sort(reverse=True)
print(f"In-place desc: {scores}")

scores.reverse()
print(f"Reversed:      {scores}")

safe_copy = scores.copy()
safe_copy.append(999)
print(f"Original: {scores} | Safe copy: {safe_copy}")

experience_years = [1, 3, 5, 8, 11]
doubled = [yr * 2 for yr in experience_years]
senior_years = [yr for yr in experience_years if yr >= 5]
print(f"Doubled: {doubled} | Senior (>=5): {senior_years}")