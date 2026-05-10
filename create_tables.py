import sqlite3
from config import DATABASE_PATH

CREATE_TABLE_QUERIES = [
    """
    CREATE TABLE IF NOT EXISTS customers (
        customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
        full_name TEXT,
        dob TEXT,
        gender TEXT,
        pan_number TEXT,
        aadhaar_number TEXT,
        address TEXT,
        city TEXT,
        state TEXT,
        phone TEXT,
        email TEXT,
        created_at TEXT,
        kyc_status TEXT
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS accounts (
        account_id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_id INTEGER,
        account_number TEXT UNIQUE,
        account_type TEXT,
        branch_code TEXT,
        created_at TEXT,
        status TEXT,
        risk_score INTEGER,
        risk_level TEXT,
        last_scored_at TEXT,
        is_flagged INTEGER,
        is_mule_confirmed INTEGER,
        FOREIGN KEY(customer_id) REFERENCES customers(customer_id)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS transactions (
        transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
        sender_account_id INTEGER,
        receiver_account_id INTEGER,
        amount REAL,
        transaction_type TEXT,
        channel TEXT,
        timestamp TEXT,
        status TEXT,
        description TEXT,
        reference_number TEXT UNIQUE,
        ip_address TEXT,
        device_id TEXT,
        geo_location TEXT,
        FOREIGN KEY(sender_account_id) REFERENCES accounts(account_id),
        FOREIGN KEY(receiver_account_id) REFERENCES accounts(account_id)
    )
    """
]


def create_tables():
    with sqlite3.connect(DATABASE_PATH) as conn:
        cursor = conn.cursor()
        for query in CREATE_TABLE_QUERIES:
            cursor.execute(query)
        conn.commit()


if __name__ == "__main__":
    create_tables()
