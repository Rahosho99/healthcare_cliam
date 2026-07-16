import random
from datetime import datetime, timedelta

import pandas as pd

first_names = [
    "Aarav", "Vivaan", "Aditya", "Vihaan", "Arjun", "Sai", "Reyansh", "Ayaan",
    "Krishna", "Ishaan", "Ananya", "Aadhya", "Diya", "Myra", "Sara", "Anika",
    "Aarohi", "Pari", "Kiara", "Navya", "Rohan", "Kabir", "Dev", "Om",
    "Neha", "Priya", "Riya", "Sneha", "Kavya", "Meera", "John", "Emily",
    "Michael", "Sarah", "David", "Emma", "James", "Olivia", "Robert", "Sophia",
]

last_names = [
    "Sharma", "Patel", "Singh", "Kumar", "Gupta", "Reddy", "Nair", "Mehta",
    "Iyer", "Joshi", "Chopra", "Malhotra", "Verma", "Das", "Khan", "Roy",
    "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis",
]

rows = []
for i in range(1, 101):
    first = random.choice(first_names)
    last = random.choice(last_names)
    name = f"{first} {last}"
    emp_id = f"EMP{i:03d}"
    salary = random.randint(30000, 150000)
    age = random.randint(22, 60)
    doj = datetime(2015, 1, 1) + timedelta(days=random.randint(0, 3650))
    email = f"{first.lower()}.{last.lower()}{i}@company.com"

    rows.append(
        {
            "emp_id": emp_id,
            "employee name": name,
            "salary": salary,
            "age": age,
            "DOJ": doj.strftime("%Y-%m-%d"),
            "email_id": email,
        }
    )

df = pd.DataFrame(rows)
df.to_csv("employee_data.csv", index=False)

print(df.head())
print("Rows:", len(df))
print("Saved: employee_data.csv")
