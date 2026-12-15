"""Timezone-aware UTC datetime arithmetic, parsing, and ISO-8601 JSON serialization."""

import json
from datetime import datetime, timedelta, timezone

now_utc = datetime.now(timezone.utc)
deadline = now_utc + timedelta(days=5, hours=3)

print(f"UTC Now:  {now_utc.strftime('%Y-%m-%d %H:%M %Z')}")
print(f"Deadline: {deadline.strftime('%d %b %Y, %I:%M %p')}")

date_str = "2026-12-14 10:30:00"
parsed_date = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
print(f"Parsed year: {parsed_date.year} | Month: {parsed_date.month}")

event = {
    "title": "Python Workshop",
    "created_at": now_utc.isoformat(),
    "speakers": ["Farhan", "Aarav"],
}

json_text = json.dumps(event, indent=2)
print("\n--- JSON Output ---")
print(json_text)

restored = json.loads(json_text)
print(f"Restored event: {restored['title']}")
