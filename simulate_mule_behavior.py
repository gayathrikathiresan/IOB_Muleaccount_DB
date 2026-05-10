import os
from config import DATABASE_PATH
import os
from config import DATABASE_PATH
from create_tables import create_tables
from generate_customers import generate_customers
from generate_accounts import generate_accounts
from generate_transactions import generate_transactions
from export_to_csv import export_all


def reset_database():
    if os.path.exists(DATABASE_PATH):
        os.remove(DATABASE_PATH)
        print(f"Removed existing database file: {DATABASE_PATH}")


def main():
    reset_database()
    create_tables()
    print("Created fresh database schema...")

    generate_customers(count=25000)
    print("Inserted 25,000 customers.")

    generate_accounts(count=25000, customer_count=25000)
    print("Inserted 25,000 accounts.")

    generate_transactions(count=25000, account_count=25000)
    print("Inserted 25,000 transactions.")

    export_all()
    print("Exported CSV files to exports/.")
    print("Mule database simulation setup complete.")


if __name__ == "__main__":
    main()
