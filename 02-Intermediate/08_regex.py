"""Regular expression extraction, search, masking, and validation with re."""

import re

text = "Contact Farhan at farhan@example.com or call +91-9876543210. Backup: admin@site.org"

emails = re.findall(r"[\w.-]+@[\w.-]+\.\w+", text)
print(f"Found emails: {emails}")

phone_match = re.search(r"\+91-\d{10}", text)
if phone_match:
    print(f"Found phone:  {phone_match.group()}")

masked_text = re.sub(r"\d{10}", "**********", text)
print(f"Masked text:  {masked_text}")

username = "farhan_11"
is_valid = bool(re.match(r"^[a-zA-Z0-9_]{4,12}$", username))
print(f"Is '{username}' valid? {is_valid}")