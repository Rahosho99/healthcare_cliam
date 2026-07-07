import pandas as pd
import random
from datetime import datetime
df = pd.read_csv("../data/output/medical_claims.csv")

print("Original Records :", len(df))

updates = df.sample(
    n=1000,
    random_state=100
).copy()

print("Update Records :", len(updates))

updates["paid_amount"] = (
    updates["paid_amount"] +
    updates["paid_amount"].apply(
        lambda x: random.randint(100,1000)
    )
)

updates["payment_flag"] = "Y"

updates["adjudication_flag"] = "Y"

updates["claim_status"] = "PAID"

updates["last_updated_timestamp"] = datetime.now()
updates.to_csv(
    "../data/output/medical_claims_updates.csv",
    index=False
)

print("Incremental File Created Successfully")

print(updates.shape)

