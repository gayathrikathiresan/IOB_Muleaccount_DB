import sqlite3

DB_PATH = "mule_database.db"
TABLES_TO_SHOW = ["customers", "accounts", "transactions"]
ROWS_TO_SHOW = 10


def print_table_preview(cursor, table_name, limit=ROWS_TO_SHOW):
    cursor.execute(f"SELECT * FROM {table_name} LIMIT {limit}")
    rows = cursor.fetchall()
    columns = [desc[0] for desc in cursor.description]

    print(f"\n=== {table_name} (showing up to {limit} rows) ===")
    print(" | ".join(columns))
    print("-" * 80)
    for row in rows:
        print(" | ".join(str(value) for value in row))


def main():
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")
        tables = [row[0] for row in cursor.fetchall()]

        print("Found tables:", ", ".join(tables))

        for table_name in TABLES_TO_SHOW:
            if table_name in tables:
                print_table_preview(cursor, table_name)
            else:
                print(f"Table '{table_name}' not found.")


if __name__ == "__main__":
    main()
