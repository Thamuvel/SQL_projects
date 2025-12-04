import psycopg2
import csv

conn = psycopg2.connect(
    dbname="ecommerce",
    user="postgres",
    password="admin",
    host="localhost"
)

cur = conn.cursor()

with open("ecommerce_sales.csv") as f:
    reader = csv.DictReader(f)
    for row in reader:
        cur.execute("""
            INSERT INTO fact_sales (customer_id, product_id, date_key, quantity, amount)
            VALUES (%s, %s, %s, %s, %s)
        """, (
            row["customer_id"],
            row["product_id"],
            row["date"],
            row["quantity"],
            row["amount"]
        ))

conn.commit()
print("ETL Loaded Successfully ✔")
