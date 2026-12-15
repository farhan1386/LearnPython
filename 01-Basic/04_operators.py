"""Arithmetic, assignment, comparison, logical, identity, membership, and bitwise operators."""

a, b = 17, 5
print(f"Addition:       {a + b}")
print(f"Subtraction:    {a - b}")
print(f"Multiplication: {a * b}")
print(f"Division:       {a / b}")
print(f"Floor Division: {a // b}")
print(f"Modulus:        {a % b}")
print(f"Exponentiation: {2 ** 4}")

score = 10
score += 5
score -= 3
score *= 2
score //= 4
print(f"Final score: {score}")

if (length := len("Farhan Ahmed")) > 5:
    print(f"Walrus captured length: {length}")

print(f"Equal:          {10 == 10}")
print(f"Not Equal:      {10 != 5}")
print(f"Greater Than:   {10 > 5}")
print(f"Less or Equal:  {5 <= 5}")

experience = 11
has_degree = True
print(f"and:            {experience >= 5 and has_degree}")
print(f"or:             {experience > 20 or has_degree}")
print(f"not:            {not False}")

list_a = [1, 2, 3]
list_b = [1, 2, 3]
list_c = list_a
print(f"Same values (==): {list_a == list_b}")
print(f"Same object (is): {list_a is list_b}")
print(f"Same object (is): {list_a is list_c}")

skills = ["Python", "SQL", "Docker"]
print(f"'Python' in skills:   {'Python' in skills}")
print(f"'Java' not in skills: {'Java' not in skills}")

print(f"AND (5 & 3): {5 & 3}")
print(f"OR  (5 | 3): {5 | 3}")
print(f"XOR (5 ^ 3): {5 ^ 3}")
