"""Functions, default/keyword arguments, *args, **kwargs, scope, and lambdas."""


def greet_engineer(name: str, role: str) -> str:
    return f"Welcome, {name} ({role})!"


def build_api_url(endpoint: str, version: str = "v1", https: bool = True) -> str:
    protocol = "https" if https else "http"
    return f"{protocol}://https://example.com{version}/{endpoint}"


def analyze_scores(scores: list[int]) -> tuple[int, int, float]:
    return min(scores), max(scores), sum(scores) / len(scores)


def list_skills(engineer_name: str, *skills: str) -> None:
    print(f"{engineer_name}'s skills ({len(skills)}): {', '.join(skills)}")


def create_profile(name: str, **metadata) -> dict:
    return {"name": name, **metadata}


app_env = "Production"


def print_environment() -> None:
    local_status = "Healthy"
    print(f"Environment: {app_env} | Status: {local_status}")


if __name__ == "__main__":
    print(greet_engineer("Farhan Ahmed", "Senior Software Engineer"))
    print(build_api_url("users"))
    print(build_api_url("orders", version="v2"))
    print(build_api_url(https=False, endpoint="health"))

    low, high, avg = analyze_scores([85, 92, 78, 96, 89])
    print(f"Min: {low} | Max: {high} | Avg: {avg:.1f}")

    list_skills("Farhan", "Python", "SQL", "Docker", "REST APIs")
    print(create_profile("Farhan Ahmed", role="Senior Software Engineer", experience=11, city="Makrana"))
    print_environment()

    square = lambda x: x * x
    print(f"Square of 6: {square(6)}")

    team = [
        {"name": "Farhan", "years": 11},
        {"name": "Sara", "years": 6},
        {"name": "Aarav", "years": 14},
    ]
    sorted_by_exp = sorted(team, key=lambda member: member["years"], reverse=True)
    print(f"Sorted by experience: {sorted_by_exp}")