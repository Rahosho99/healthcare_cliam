import pandas as pd
import random
from faker import Faker
from datetime import timedelta
import uuid

fake = Faker()

providers = pd.read_csv("../data/provider_master.csv")
members = pd.read_csv("../data/member_eligibility.csv")
diagnosis = pd.read_csv("../data/diagnosis_lookup.csv")

provider_ids = providers["provider_id"].tolist()

member_ids = members["member_id"].tolist()

diagnosis_codes = diagnosis["diagnosis_code"].tolist()

procedure_codes = [
    "99213",
    "99214",
    "99215",
    "93000",
    "80053",
    "71045",
    "85025",
    "36415",
    "70450",
    "72148"
]

source_systems = [
    "EPIC",
    "Cerner",
    "Meditech"
]

claims = []

for i in range(1, 50001):

    member = members.sample(1).iloc[0]

    provider = random.choice(provider_ids)

    diagnosis_code = random.choice(diagnosis_codes)

    service_date = fake.date_between(
        start_date="-4y",
        end_date="today"
    )

    admission_date = service_date

    stay = random.randint(0,5)

    discharge_date = admission_date + timedelta(days=stay)

    claim_received = discharge_date + timedelta(days=random.randint(1,7))

    billed = random.randint(1000,40000)

    allowed = round(billed * random.uniform(0.75,0.95),2)

    paid = round(allowed * random.uniform(0.85,1.00),2)

    status = random.random()

    if status < 0.80:
        adjudication = "Y"
        payment = "Y"
        claim_status = "PAID"

    elif status < 0.95:
        adjudication = "Y"
        payment = "N"
        claim_status = "APPROVED"

    else:
        adjudication = "N"
        payment = "N"
        claim_status = "DENIED"

    claims.append({

        "claim_id": f"CLM{i:06}",

        "member_id": member["member_id"],

        "provider_id": provider,

        "diagnosis_code": diagnosis_code,

        "procedure_code": random.choice(procedure_codes),

        "service_date": service_date,

        "admission_date": admission_date,

        "discharge_date": discharge_date,

        "billed_amount": billed,

        "allowed_amount": allowed,

        "paid_amount": paid,

        "adjudication_flag": adjudication,

        "payment_flag": payment,

        "claim_status": claim_status,

        "source_system": random.choice(source_systems),

        "claim_received_date": claim_received,

        "last_updated_timestamp": fake.date_time_between(
            start_date="-90d",
            end_date="now"
        )

    })
# ==========================================
# Convert list to DataFrame
# ==========================================

df = pd.DataFrame(claims)

print(df.head())
print(df.shape)
print(df["claim_status"].value_counts())

# ==========================================
# Add 500 Duplicate Records
# ==========================================

duplicate_records = df.sample(500, random_state=42)

df = pd.concat([df, duplicate_records], ignore_index=True)

print("\nAfter adding duplicates:", df.shape)

duplicate_count = df["claim_id"].duplicated().sum()

print("Duplicate Claim IDs:", duplicate_count)

print("\nSample Duplicate Claims:")

print(
    df[df["claim_id"].duplicated(keep=False)]
      .sort_values("claim_id")
      .head(10)
)

# ==========================================
# Save Final File
# ==========================================

df.to_csv(
    "../data/output/medical_claims.csv",
    index=False
)

print("\nMedical Claims File Created Successfully")
print("Final Rows:", len(df))