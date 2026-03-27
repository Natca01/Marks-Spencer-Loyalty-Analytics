import pandas as pd
from faker import Faker
import random

fake = Faker('en_GB')  # Using UK locale for M&S authenticity
rows = 10000  # Scaling to a manageable but professional size

data = []

for _ in range(rows):
    customer_id = f"M&S-{fake.unique.random_number(digits=8)}"
    # M&S Specific Segments
    dept_pref = random.choice(['Food', 'Menswear', 'Womenswear', 'Home', 'Beauty'])
    loyalty_tier = random.choices(['Standard', 'Silver', 'Gold', 'Platinum'], weights=[50, 30, 15, 5])[0]

    data.append({
        "customer_id": customer_id,
        "name": fake.name(),
        "email": fake.ascii_free_email(),
        "signup_date": fake.date_between(start_date='-3y', end_date='today'),
        "preferred_department": dept_pref,
        "loyalty_tier": loyalty_tier,
        "is_active_sparks_user": random.choice([True, True, True, False]),  # 75% active
        "total_points_earned": random.randint(100, 50000),
        "last_store_visited": fake.city() + " M&S Hall"
    })

df = pd.DataFrame(data)

# Exporting for BigQuery Ingestion
df.to_csv('ms_sparks_loyalty_data.csv', index=False)
print("Dataset 'ms_sparks_loyalty_data.csv' generated successfully!")