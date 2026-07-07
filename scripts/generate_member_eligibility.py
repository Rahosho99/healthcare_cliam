import pandas as pd
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()

plans = [
    "Gold PPO",
    "Silver HMO",
    "Bronze PPO",
    "Platinum PPO",
    "Basic HMO"
]

genders = ["M", "F"]

rows = []

for i in range(1, 15001):

    coverage_start = fake.date_between(
        start_date='-5y',
        end_date='-1y'
    )

    coverage_end = coverage_start + timedelta(days=random.randint(365, 1825))

    rows.append({

        "member_id": f"M{i:06}",

        "first_name": fake.first_name(),

        "last_name": fake.last_name(),

        "dob": fake.date_of_birth(
            minimum_age=18,
            maximum_age=85
        ),

        "gender": random.choice(genders),

        "plan_name": random.choice(plans),

        "coverage_start": coverage_start,

        "coverage_end": coverage_end,

        "phone": fake.msisdn()[:10],

        "email": fake.email(),

        "ssn": fake.ssn(),

        "last_updated_timestamp": fake.date_time_between(
            start_date='-90d',
            end_date='now'
        )

    })

df = pd.DataFrame(rows)

df.to_csv("member_eligibility.csv", index=False)

print(df.head())

print("\nTotal Members :", len(df))