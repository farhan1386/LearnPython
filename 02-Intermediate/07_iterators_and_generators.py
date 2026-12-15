"""Memory-efficient lazy iteration using iterators, yield generators, and generator expressions."""


def countdown(start: int):
    while start > 0:
        yield start
        start -= 1


if __name__ == "__main__":
    skills = ["Python", "SQL", "Docker"]
    skill_iter = iter(skills)
    print(f"First:  {next(skill_iter)}")
    print(f"Second: {next(skill_iter)}")

    print("\n--- Countdown Generator ---")
    for number in countdown(3):
        print(f"T-minus {number}")

    squares_gen = (n * n for n in range(1, 6))
    print(f"\nGenerated squares: {list(squares_gen)}")