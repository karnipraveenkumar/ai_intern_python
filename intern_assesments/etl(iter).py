# Employee data cleaning

employees = [
    {"id": 101, "name": "Rahul", "salary": 25000},
    {"id": 102, "name": "Ravi", "salary": 30000},
    {"id": 103, "name": None, "salary": 40000},
    {"id": 101, "name": "Rahul", "salary": 25000},
    {"id": 104, "name": "Krishna", "salary": None},
    {"id": 105, "name": "Praveen", "salary": 50000}
]

records = iter(employees)

seen_ids = set()
valid_records = []

for employee in records:

    # 1. Check NULL values
    if (
        employee["id"] is None
        or employee["name"] is None
        or employee["salary"] is None
    ):
        print("NULL record:", employee)
        continue

    # 2. Check empty employee name
    if employee["name"].strip() == "":
        print("Empty name:", employee)
        continue

    # 3. Check duplicate employee ID
    if employee["id"] in seen_ids:
        print("Duplicate record:", employee)
        continue

    # 4. Check invalid salary
    if employee["salary"] < 0:
        print("Invalid salary:", employee)
        continue

    # 5. Store valid employee ID
    seen_ids.add(employee["id"])

    # 6. Process valid record
    valid_records.append(employee)

print("\nCleaned employee records:")

for employee in valid_records:
    print(employee)