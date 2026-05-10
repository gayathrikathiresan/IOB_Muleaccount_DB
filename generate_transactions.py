import random
import sqlite3
from faker import Faker
from config import DATABASE_PATH


def generate_transactions(count=25000, account_count=25000):
    fake = Faker()
    transaction_types = ["UPI", "NEFT", "IMPS", "RTGS"]
    channels = ["mobile", "web", "branch", "ATM"]
    statuses = ["success", "failed", "reversed"]

    transactions = []
    for _ in range(count):
        sender_account_id = random.randint(1, account_count)
        receiver_account_id = random.randint(1, account_count)
        while receiver_account_id == sender_account_id:
            receiver_account_id = random.randint(1, account_count)

        amount = round(random.uniform(10.0, 20000.0), 2)
        transaction_type = random.choice(transaction_types)
        channel = random.choice(channels)
        timestamp = fake.date_time_between(start_date="-1y", end_date="now").strftime("%Y-%m-%d %H:%M:%S")
        status = random.choices(statuses, weights=[0.85, 0.1, 0.05])[0]
        description = fake.sentence(nb_words=6)
        reference_number = f"REF{_ + 1:08d}"
        ip_address = fake.ipv4_public()
        device_id = fake.bothify(text="DEV-????-####")
        geo_location = f"{fake.latitude()}, {fake.longitude()}"

        transactions.append(
            (
                sender_account_id,
                receiver_account_id,
                amount,
                transaction_type,
                channel,
                timestamp,
                status,
                description,
                reference_number,
                ip_address,
                device_id,
                geo_location,
            )
        )

    with sqlite3.connect(DATABASE_PATH) as conn:
        cursor = conn.cursor()
        cursor.executemany(
            """
            INSERT INTO transactions (
                sender_account_id, receiver_account_id, amount, transaction_type,
                channel, timestamp, status, description, reference_number,
                ip_address, device_id, geo_location
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            transactions,
        )
        conn.commit()


if __name__ == "__main__":
    generate_transactions()
