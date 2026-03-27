import pandas as pd
from google.cloud import bigquery
import os

# 1. Credentials Setup (Your verified JSON key)
os.environ[
    "GOOGLE_APPLICATION_CREDENTIALS"] = r"C:\Users\ASUS\PycharmProjects\Marks_Spencer\keys\ms-analytics-project-c7418ca6427a.json"

client = bigquery.Client()


def upload_ms_data():
    # 2. Pointing exactly to your file in the root folder
    file_path = r"C:\Users\ASUS\PycharmProjects\Marks_Spencer\ms_sparks_loyalty_data.csv"

    # Target table in your BigQuery Sandbox
    table_id = 'ms-analytics-project.m_and_s_analytics.raw_sparks_loyalty'

    try:
        # Load your 10,000 synthetic M&S records
        df = pd.read_csv(file_path)

        job_config = bigquery.LoadJobConfig(
            write_disposition="WRITE_TRUNCATE",  # Replaces old data with new
            source_format=bigquery.SourceFormat.CSV,
            autodetect=True,
        )

        print(f"🚀 Uploading {len(df)} records to BigQuery...")

        # Start the load job
        job = client.load_table_from_dataframe(df, table_id, job_config=job_config)
        job.result()  # Wait for completion

        print("✅ Ingestion Complete! Data is now in your BigQuery Console.")

    except Exception as e:
        print(f"❌ Error during upload: {e}")


if __name__ == "__main__":
    upload_ms_data()