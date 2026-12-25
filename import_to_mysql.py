
import os
import pandas as pd
import mysql.connector
from dotenv import load_dotenv

# Load database credentials from .env
load_dotenv()

# Read cleaned dataset
csv_path = "data/cleaned/fintech_customers_cleaned.csv"
df = pd.read_csv(csv_path)

print("Dataset loaded successfully")
print("Total records:", len(df))

# Convert missing values into Python None (MySQL NULL)
df = df.astype(object).where(pd.notna(df), None)

# Convert NumPy values into normal Python values
def clean_value(value):
    if value is None or pd.isna(value):
        return None
    if hasattr(value, "item"):
        return value.item()
    return value

# Connect to MySQL
connection = None
cursor = None

try:
    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

    cursor = connection.cursor()
    print("MySQL connected successfully")

    # Prepare INSERT query
    columns = ", ".join(f"`{col}`" for col in df.columns)
    placeholders = ", ".join(["%s"] * len(df.columns))

    query = f"""
        INSERT INTO customers ({columns})
        VALUES ({placeholders})
    """

    # Import records in batches
    batch_size = 2000

    for start in range(0, len(df), batch_size):
        batch = df.iloc[start:start + batch_size]

        records = [
            tuple(clean_value(value) for value in row)
            for row in batch.itertuples(index=False, name=None)
        ]

        cursor.executemany(query, records)
        connection.commit()

        imported = min(start + batch_size, len(df))
        print(f"Imported {imported} / {len(df)} records")

    print("\nImport completed successfully!")

except Exception as error:
    if connection:
        connection.rollback()

    print("\nImport failed:", error)

finally:
    if cursor:
        cursor.close()

    if connection and connection.is_connected():
        connection.close()

    print("Database connection closed")
