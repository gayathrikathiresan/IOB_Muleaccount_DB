import random
import sqlite3
from faker import Faker
from config import DATABASE_PATH


def generate_customers(count=25000):
    fake = Faker()
    statuses = ["pending", "verified", "rejected"]
    genders = ["male", "female", "other"]
    today = fake.date_time_this_year().strftime("%Y-%m-%d %H:%M:%S")

    customers = []
    for _ in range(count):
        full_name = fake.name()
        dob = fake.date_of_birth(minimum_age=18, maximum_age=75).strftime("%Y-%m-%d")
        gender = random.choice(genders)
        pan_number = fake.bothify(text="?????9999?", letters="ABCDEFGHIJKLMNOPQRSTUVWXYZ")
        aadhaar_number = fake.bothify(text="##########")
        address = fake.street_address()
        city = fake.city()
        state = fake.state()
        phone = fake.phone_number()
        email = fake.unique.safe_email()
        created_at = fake.date_time_between(start_date="-2y", end_date="now").strftime("%Y-%m-%d %H:%M:%S")
        kyc_status = random.choice(statuses)

        customers.append(
            (
                full_name,
                dob,
                gender,
                pan_number,
                aadhaar_number,
                address,
                city,
                state,
                phone,
                email,
                created_at,
                kyc_status,
            )
        )

    with sqlite3.connect(DATABASE_PATH) as conn:
        cursor = conn.cursor()
        cursor.executemany(
            """
            INSERT INTO customers (
                full_name, dob, gender, pan_number, aadhaar_number,
                address, city, state, phone, email, created_at, kyc_status
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            customers,
        )
        conn.commit()


if __name__ == "__main__":
    generate_customers()
