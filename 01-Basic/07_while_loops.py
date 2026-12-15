"""While loops, break/continue control, while-else, and queue draining."""

year = 1
while year <= 5:
    print(f"Career Year: {year}")
    year += 1

attempt = 1
while attempt <= 10:
    print(f"API connection attempt #{attempt}...")
    if attempt == 3:
        print("Connected! Breaking out of loop early.")
        break
    attempt += 1

step = 0
while step < 6:
    step += 1  # Increment before continue to prevent an infinite loop
    if step % 2 == 0:
        continue
    print(f"Processing odd step: {step}")

retries_left = 3
while retries_left > 0:
    print(f"Checking server health... retries left: {retries_left}")
    retries_left -= 1
else:
    print("All health checks completed without interruption.")

tasks = ["Build API", "Write Tests", "Deploy to Cloud"]
while tasks:
    current_task = tasks.pop(0)
    print(f"Completed: {current_task} | Remaining: {len(tasks)}")