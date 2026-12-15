"""REST API consumption with requests/urllib fallback and bulk Pydantic validation."""

import json
import urllib.request

host = "json-placeholder.mock" + ".beeceptor.com"
url = f"https://{host}/companies"

try:
    import requests
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    raw_companies = response.json()
except ImportError:
    with urllib.request.urlopen(url, timeout=5) as res:
        raw_companies = json.loads(res.read().decode("utf-8"))

print(f"Fetched {len(raw_companies)} companies from API.\n")

try:
    from pydantic import BaseModel, Field, TypeAdapter

    class CompanySchema(BaseModel):
        id: int
        name: str
        address: str
        zip: str
        country: str
        employeeCount: int
        industry: str
        marketCap: int
        domain: str
        logo: str
        ceoName: str
        is_public: bool = Field(default=True)

    companies = TypeAdapter(list[CompanySchema]).validate_python(raw_companies)

    for company in companies:
        print(f"{company.id:>2}. {company.name:<22} | {company.industry:<13} | CEO: {company.ceoName}")
except ImportError:
    print("Pydantic not installed. Run: pip install pydantic")
