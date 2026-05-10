import random
import sqlite3
from faker import Faker
from config import DATABASE_PATH


def get_risk_level(score):
    if score < 40:
        return "low"
    if score < 70:
        return "medium"
    return "high"


def generate_accounts(count=25000, customer_count=25000):
    fake = Faker()
    account_types = ["savings", "current"]
    branch_codes = ["BR001", "BR002", "BR003", "BR010", "BR020"]
    statuses = ["active", "frozen", "blocked"]

    accounts = []
    for i in range(count):
        customer_id = random.randint(1, customer_count)
        account_number = fake.unique.bban()
        account_type = random.choice(account_types)
        branch_code = random.choice(branch_codes)
        created_at_dt = fake.date_time_between(start_date="-2y", end_date="now")
        status = random.choices(statuses, weights=[0.8, 0.15, 0.05])[0]
        risk_score = random.randint(0, 100)
        risk_level = get_risk_level(risk_score)
        last_scored_at_dt = fake.date_time_between(start_date=created_at_dt, end_date="now")
        created_at = created_at_dt.strftime("%Y-%m-%d %H:%M:%S")
        last_scored_at = last_scored_at_dt.strftime("%Y-%m-%d %H:%M:%S")
        is_flagged = random.choice([0, 1])
        is_mule_confirmed = random.choice([0, 1])

        accounts.append(
            (
                customer_id,
                account_number,
                account_type,
                branch_code,
                created_at,
                status,
                risk_score,
                risk_level,
                last_scored_at,
                is_flagged,
                is_mule_confirmed,
            )
        )

    with sqlite3.connect(DATABASE_PATH) as conn:
        cursor = conn.cursor()
        cursor.executemany(
            """
            INSERT INTO accounts (
                customer_id, account_number, account_type, branch_code,
                created_at, status, risk_score, risk_level, last_scored_at,
                is_flagged, is_mule_confirmed
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            accounts,
        )
        conn.commit()


if __name__ == "__main__":
    generate_accounts()
