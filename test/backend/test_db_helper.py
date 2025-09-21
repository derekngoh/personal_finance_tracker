from backend import db_helper
import pandas as pd

def test_fetch_expense_for_date():
    expenses = db_helper.fetch_expenses_for_date("2024-08-02")
    assert expenses[0]['expense_date'] == pd.to_datetime('2024-08-02').date(), "Wrong date fetched."

def test_fetch_expense_for_date_invalid_date():
    expenses = db_helper.fetch_expenses_for_date("9999-08-02")
    assert len(expenses) == 0, "Should return empty for invalid date."

def test_fetch_expense_for_date_empty():
    expenses = db_helper.fetch_expenses_for_date("1985-08-02")
    assert len(expenses) == 0, "Should return empty for dates with no entries."

def test_delete_expenses_existing_date():
    db_helper.insert_expense("2024-08-10", 20, "Food", "Test delete")
    db_helper.delete_expenses_for_date("2024-08-10")
    expenses = db_helper.fetch_expenses_for_date("2024-08-10")
    assert len(expenses) == 0, "Expenses were not deleted."


def test_delete_expenses_non_existing_date():
    db_helper.delete_expenses_for_date("1999-01-01")  # No error should occur
    expenses = db_helper.fetch_expenses_for_date("1999-01-01")
    assert len(expenses) == 0, "Should still be empty for non-existing date."


def test_delete_expenses_multiple_entries():
    db_helper.insert_expense("2024-08-11", 10, "Food", "Test 1")
    db_helper.insert_expense("2024-08-11", 15, "Transport", "Test 2")
    db_helper.delete_expenses_for_date("2024-08-11")
    expenses = db_helper.fetch_expenses_for_date("2024-08-11")
    assert len(expenses) == 0, "Multiple entries were not deleted."

def test_insert_single_expense():
    db_helper.insert_expense("2024-08-12", 30, "Groceries", "Apples")
    expenses = db_helper.fetch_expenses_for_date("2024-08-12")
    assert any(e['notes'] == "Apples" for e in expenses), "Expense not inserted."


def test_insert_expense_with_zero_amount():
    db_helper.insert_expense("2024-08-13", 0, "Misc", "Zero test")
    expenses = db_helper.fetch_expenses_for_date("2024-08-13")
    assert any(e['amount'] == 0 for e in expenses), "Zero amount expense not inserted."


def test_insert_expense_empty_notes():
    db_helper.insert_expense("2024-08-14", 25, "Utilities", "")
    expenses = db_helper.fetch_expenses_for_date("2024-08-14")
    assert any(e['category'] == "Utilities" for e in expenses), "Expense with empty notes not inserted."

def test_fetch_expense_summary_with_data():
    db_helper.insert_expense("2024-08-15", 50, "Entertainment", "Movie")
    summary = db_helper.fetch_expense_summary("2024-08-01", "2024-08-31")
    categories = [item['category'] for item in summary]
    assert "Entertainment" in categories, "Summary missing expected category."


def test_fetch_expense_summary_no_data():
    summary = db_helper.fetch_expense_summary("1990-01-01", "1990-01-31")
    assert summary == [], "Summary should be empty for empty date range."


def test_fetch_expense_summary_multiple_categories():
    db_helper.insert_expense("2024-08-16", 20, "Food", "Lunch")
    db_helper.insert_expense("2024-08-16", 40, "Transport", "Uber")
    summary = db_helper.fetch_expense_summary("2024-08-01", "2024-08-31")
    categories = [item['category'] for item in summary]
    assert "Food" in categories and "Transport" in categories, "Missing categories in summary."

