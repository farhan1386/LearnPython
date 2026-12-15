"""Dictionary lookups, safe .get(), merging with |, nesting, and comprehensions."""

engineer = {
    "name": "Farhan Ahmed",
    "role": "Senior Software Engineer",
    "experience": 11,
    "skills": ["Python", "SQL", "Docker"],
}

print(f"Name:     {engineer['name']}")
print(f"Role:     {engineer.get('role')}")
print(f"Missing:  {engineer.get('certifications')}")
print(f"Fallback: {engineer.get('certifications', 'None listed')}")

engineer["city"] = "Makrana"
engineer["experience"] = 12
engineer.update({"available": True, "role": "Staff Software Engineer"})

removed_city = engineer.pop("city")
print(f"Removed city: {removed_city} | Updated: {engineer}")

print(f"Keys:   {list(engineer.keys())}")
print(f"Values: {list(engineer.values())}")
for key, value in engineer.items():
    print(f"  {key:<12} -> {value}")

defaults = {"temperature": 0.7, "max_tokens": 512, "stream": False}
overrides = {"temperature": 0.2, "stream": True}
merged_config = defaults | overrides
print(f"\nMerged Config: {merged_config}")

team = {
    "lead": {"name": "Farhan Ahmed", "years": 11},
    "backend": {"name": "Sara Khan", "years": 6},
}
print(f"Tech Lead: {team['lead']['name']} ({team['lead']['years']} yrs)")

skills = ["Python", "SQL", "Docker", "APIs"]
skill_lengths = {skill: len(skill) for skill in skills}
print(f"Skill lengths: {skill_lengths}")