"""Standard library imports, aliases, datetime arithmetic, and environment variables."""

import math
import os
import random
from datetime import datetime, timedelta
from pathlib import Path as FilePath

print(f"Square root of 25: {math.sqrt(25)}")
print(f"Random number 1-10: {random.randint(1, 10)}")

fruits = ["Apple", "Banana", "Mango"]
print(f"Random fruit:       {random.choice(fruits)}")

today = datetime.now()
next_week = today + timedelta(days=7)
print(f"Today:              {today.strftime('%Y-%m-%d')}")
print(f"Next week:          {next_week.strftime('%Y-%m-%d')}")

print(f"Current folder:     {FilePath.cwd().name}")
app_mode = os.getenv("APP_ENV", "development")
print(f"App mode:           {app_mode}")

if __name__ == "__main__":
    print("Module check complete!")