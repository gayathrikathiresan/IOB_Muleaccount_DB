import csv
import os
import sqlite3
from config import DATABASE_PATH

EXPORT_DIR = "exports"
TABLES = ["customers", "accounts", "transactions"]


def export_table(cursor, table_name):
    cursor.execute(f"SELECT * FROM {table_name}")
    rows = cursor.fetchall()
    columns = [desc[0] for desc in cursor.description]
    os.makedirs(EXPORT_DIR, exist_ok=True)
    output_path = os.path.join(EXPORT_DIR, f"{table_name}.csv")

    with open(output_path, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(columns)
        writer.writerows(rows)

    print(f"Exported {len(rows)} rows to {output_path}")


def export_all():
    with sqlite3.connect(DATABASE_PATH) as conn:
        cursor = conn.cursor()
        for table in TABLES:
            export_table(cursor, table)


if __name__ == "__main__":
    export_all()
