import psycopg2
import csv

conn = psycopg2.connect(
    dbname="dashboard",
    user="postgres",
    password="admin",
    host="localhost"
)

cur = conn.cursor()

with open("sales_data.csv") as f:
    reader = csv.DictReader(f)
    for row in reader:
        cur.execute("""
            INSERT INTO order_items (order_id, product_id, quantity, price)
            VALUES (%s, %s, %s, %s)
        """, (
            row["order_id"],
            row["product_id"],
            row["quantity"],
            row["price"]
        ))

cur.execute("REFRESH MATERIALIZED VIEW sales_summary")
conn.commit()

print("Data Loaded & Summary Refreshed ✔")
