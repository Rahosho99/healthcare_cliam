import pandas as pd

diagnosis = [
    ("E11.9","Type 2 Diabetes Mellitus","Diabetes"),
    ("I10","Essential Hypertension","Hypertension"),
    ("J45.909","Asthma, Unspecified","Respiratory"),
    ("M54.5","Low Back Pain","Orthopedic"),
    ("F32.9","Major Depressive Disorder","Mental Health"),
    ("N39.0","Urinary Tract Infection","Infection"),
    ("K21.9","Gastroesophageal Reflux Disease","Digestive"),
    ("E78.5","Hyperlipidemia","Cholesterol"),
    ("J06.9","Upper Respiratory Infection","Respiratory"),
    ("R51","Headache","Neurology"),
    ("G43.909","Migraine","Neurology"),
    ("L20.9","Atopic Dermatitis","Dermatology"),
    ("H52.4","Presbyopia","Eye Care"),
    ("M17.9","Osteoarthritis of Knee","Orthopedic"),
    ("N18.9","Chronic Kidney Disease","Nephrology"),
    ("C50.919","Breast Cancer","Oncology"),
    ("C34.90","Lung Cancer","Oncology"),
    ("I25.10","Coronary Artery Disease","Cardiology"),
    ("I50.9","Heart Failure","Cardiology"),
    ("J44.9","COPD","Respiratory"),
    ("E66.9","Obesity","Endocrine"),
    ("F41.9","Anxiety Disorder","Mental Health"),
    ("G47.33","Sleep Apnea","Neurology"),
    ("M81.0","Osteoporosis","Orthopedic"),
    ("R73.03","Prediabetes","Diabetes"),
    ("K80.20","Gallstones","Digestive"),
    ("L03.90","Cellulitis","Infection"),
    ("A09","Infectious Gastroenteritis","Infection"),
    ("B34.9","Viral Infection","Infection"),
    ("Z00.00","Routine Health Examination","Preventive Care")
]

df = pd.DataFrame(
    diagnosis,
    columns=[
        "diagnosis_code",
        "diagnosis_description",
        "diagnosis_category"
    ]
)

df.to_csv("diagnosis_lookup.csv", index=False)

print(df.head())
print("Rows:", len(df))