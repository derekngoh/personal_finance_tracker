import mysql.connector
from contextlib import contextmanager
from backend.logging_setup import setup_logger

logger = setup_logger(__name__)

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

def fetch_expenses_for_date(expense_date):
    logger.info(f'Fetching expenses for date: {expense_date}')
    with get_db_cursor() as cursor:
        cursor.execute("SELECT * FROM expenses WHERE expense_date = %s", (expense_date,))
        expenses = cursor.fetchall()
        return(expenses)

def delete_expenses_for_date(expense_date):
    logger.info(f'Deleting expenses for date: {expense_date}')
    with get_db_cursor(commit=True) as cursor:
        cursor.execute("DELETE FROM expenses WHERE expense_date = %s", (expense_date,))

def insert_expense(expense_date, amt, category, notes):
    logger.info(f'Inserting expense for date: {expense_date}')
    with get_db_cursor(commit=True) as cursor:
        cursor.execute(
            "INSERT INTO expenses (expense_date, amount, category, notes) VALUES (%s, %s, %s, %s)", (expense_date, amt, category, notes),
        )

def fetch_expense_summary(start, end):
    logger.info(f'Fetching expense summary for date: {start} to date: {end}')
    with get_db_cursor() as cursor:
        cursor.execute(
            '''SELECT category, SUM(amount) as total_spend
                FROM expenses
                WHERE expense_date
                BETWEEN %s AND %s
                GROUP BY category; ''',
        (start, end),)
        data = cursor.fetchall()
        return data

def fetch_monthly_exp_summary(start, end):
    logger.info(f'Fetching monthly expense summary for date: {start} to date: {end}')
    with get_db_cursor() as cursor:
        cursor.execute(
            '''SELECT 
                   DATE_FORMAT(expense_date, '%b %y') AS month_year, 
                   SUM(amount) as total_amt 
            FROM expense_manager.expenses
            WHERE expense_date 
                BETWEEN %s AND %s
            GROUP BY month_year''',
            (start, end),
        )
        data = cursor.fetchall()
        return data

if __name__ == "__main__":
    # expenses = fetch_expenses_for_date("2024-08-05")
    summary = fetch_monthly_exp_summary("2023-08-06", "2025-08-20")
    print(summary, type(summary))
    # for cat, exp in summary.items():
    #     print(cat)
