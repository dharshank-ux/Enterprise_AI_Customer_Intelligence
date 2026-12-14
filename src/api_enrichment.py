import pandas as pd
import requests
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "processed" / "cleaned_customers.csv"
OUTPUT_PATH = BASE_DIR / "data" / "processed" / "enriched_customers.csv"

df = pd.read_csv(DATA_PATH)

# External API
API_URL = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(API_URL, timeout=15)
    response.raise_for_status()

    api_data = response.json()

    api_df = pd.DataFrame([
        {
            "external_id": user["id"],
            "external_city": user["address"]["city"],
            "company_name": user["company"]["name"]
        }
        for user in api_data
    ])

    # Add external reference data
    df["external_id"] = [
        (i % len(api_df)) + 1 for i in range(len(df))
    ]

    enriched_df = df.merge(
        api_df,
        on="external_id",
        how="left"
    )

    enriched_df.to_csv(OUTPUT_PATH, index=False)

    print("API ENRICHMENT COMPLETED!")
    print("Total Customers:", len(enriched_df))
    print("External API Records:", len(api_df))
    print("Saved:", OUTPUT_PATH)

except requests.RequestException as error:
    print("API request failed:", error)