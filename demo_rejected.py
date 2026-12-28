from src.validation.schemas import validate_records

# Made-up test record for the demo. It is NOT real API data.
bad = {"id": "demo/bad-model", "name": "Demo bad model", "context_length": -1}

valid, rejected = validate_records([bad])
print("valid:", len(valid), "| rejected:", len(rejected))
print(rejected[0]["reason"])