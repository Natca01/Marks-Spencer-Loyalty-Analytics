import pandas as pd
import numpy as np
from datetime import datetime


def validate_ms_data(file_path):
    print(f"--- Starting Validation for: {file_path} ---")
    df = pd.read_csv(file_path)

    # 1. Check for Duplicate Customer IDs
    duplicate_count = df.duplicated(subset=['customer_id']).sum()
    if duplicate_count > 0:
        print(f"❌ Alert: Found {duplicate_count} duplicate Customer IDs.")
    else:
        print("✅ Success: No duplicate Customer IDs found.")

    # 2. Check for Null Values in Critical Fields
    # Mirroring your expertise in Data Cleaning and Validation [cite: 10, 30]
    critical_cols = ['customer_id', 'loyalty_tier', 'preferred_department']
    null_report = df[critical_cols].isnull().sum()
    if null_report.sum() > 0:
        print(f"❌ Alert: Missing values found:\n{null_report}")
    else:
        print("✅ Success: No nulls in critical columns.")

    # 3. Logical Consistency: Signup Date
    # Ensuring no "future" signups exist
    df['signup_date'] = pd.to_datetime(df['signup_date'])
    future_dates = df[df['signup_date'] > datetime.now()]
    if not future_dates.empty:
        print(f"❌ Alert: Found {len(future_dates)} records with future signup dates.")
    else:
        print("✅ Success: All signup dates are logically valid.")

    # 4. Value Constraints (Domain Knowledge)
    valid_tiers = ['Standard', 'Silver', 'Gold', 'Platinum']
    invalid_tiers = df[~df['loyalty_tier'].isin(valid_tiers)]
    if not invalid_tiers.empty:
        print(f"❌ Alert: Found {len(invalid_tiers)} invalid loyalty tiers.")
    else:
        print("✅ Success: All loyalty tiers match M&S business rules.")


if __name__ == "__main__":
    validate_ms_data('ms_sparks_loyalty_data.csv')