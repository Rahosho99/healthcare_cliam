import pandas as pd
import random
from faker import Faker

fake = Faker()

provider_types = [
    "Hospital",
    "Clinic",
    "Physician"
]

specialties = [
    "Cardiology",
    "Orthopedics",
    "Neurology",
    "Oncology",
    "General Medicine",
    "Dermatology",
    "Pediatrics"
]

rows = []

for i in range(1,3001):

    rows.append({

        "provider_id":f"P{i:05}",

        "provider_name":fake.company(),

        "npi_number":str(random.randint(1000000000,9999999999)),

        "provider_type":random.choice(provider_types),

        "specialty":random.choice(specialties),

        "city":fake.city(),

        "state":fake.state()

    })

df = pd.DataFrame(rows)

df.to_csv("provider_master.csv",index=False)

print(df.head())
print("Rows:",len(df))