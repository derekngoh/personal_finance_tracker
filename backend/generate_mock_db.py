import mysql.connector
import random
from datetime import datetime, timedelta
from contextlib import contextmanager
from faker import Faker

@contextmanager
def get_db_cursor(commit=False):
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        passwd="your_pw",
        database="expense_manager",
    )

    if db.is_connected:
        print("Database connection established")
    else:
        print("Database connection failed")

    cursor = db.cursor(dictionary=True)
    yield cursor

    if commit:
        db.commit()

    cursor.close()
    db.close()


def create_expenses_table_if_not_exists():
    with get_db_cursor(commit=True) as cursor:
        # Check if table already exists
        cursor.execute("""
                       SELECT COUNT(*) as count
                       FROM information_schema.tables
                       WHERE table_schema = DATABASE()
                         AND table_name = 'expenses'
                       """)
        result = cursor.fetchone()
        table_exists = result['count'] == 1

        if not table_exists:
            create_table_query = """
                                 CREATE TABLE expenses \
                                 ( \
                                     id           INT AUTO_INCREMENT PRIMARY KEY, \
                                     expense_date DATE, \
                                     amount       DECIMAL(10, 2), \
                                     category     VARCHAR(50), \
                                     notes        TEXT
                                 ); \
                                 """
            cursor.execute(create_table_query)

            print("✅ Table 'expenses' created.")
            return True  # Table was created
        else:
            print("ℹ️ Table 'expenses' already exists.")
            return False  # Table already existed


def generate_dates_for_month(year, month):
    days_in_month = (datetime(year, month % 12 + 1, 1) - timedelta(days=1)).day
    days = random.sample(range(1, days_in_month + 1), k=min(10, days_in_month))  # 20–25 days
    return [datetime(year, month, d).date() for d in days]

def generate_random_expenses(lang='en_US'):
    faker = Faker(lang)
    categories = [
        "Rent", "Food", "Shopping", "Entertainment", "Other",
        "Transport", "Misc", "Personal Care", "Utilities"
    ]
    amount_ranges = {
        "Rent": (500, 2000),
        "Food": (5, 50),
        "Shopping": (20, 300),
        "Entertainment": (10, 100),
        "Other": (5, 150),
        "Transport": (1, 25),
        "Misc": (2, 50),
        "Personal Care": (10, 80),
        "Utilities": (50, 300)
    }

    with get_db_cursor(commit=True) as cursor:
        for year in range(2020, 2026):
            for month in range(1, 13):
                expense_dates = generate_dates_for_month(year, month)

                for expense_date in expense_dates:
                    category = random.choice(categories)
                    amount = round(random.uniform(*amount_ranges[category]), 2)
                    notes = faker.sentence()  # 👈 Faker used here

                    cursor.execute("""
                                   INSERT INTO expenses (expense_date, amount, category, notes)
                                   VALUES (%s, %s, %s, %s)
                                   """, (expense_date, amount, category, notes))

    print("✅ Fake expense data generated successfully.")


if __name__ == "__main__":
    table_exist = create_expenses_table_if_not_exists()
    if table_exist:
        generate_random_expenses(lang='en_US')

