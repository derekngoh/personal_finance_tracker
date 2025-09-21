from fastapi import FastAPI, HTTPException
from datetime import date
from backend import db_helper
from typing import List
from pydantic import BaseModel
app = FastAPI()

class Expense(BaseModel):
    amount: float
    category: str
    notes: str

class DateRange(BaseModel):
    start_date: date
    end_date: date

@app.get("/expenses/{expense_date}", response_model=List[Expense])
def get_expenses(expense_date: date):
    expenses = db_helper.fetch_expenses_for_date(expense_date)
    if expenses is None:
        raise HTTPException(status_code=500, detail="No data found. Failed to retrieve data summary.")

    return expenses

@app.delete("/expenses/{expense_date}")
def delete_expense(expense_date: date):
    db_helper.delete_expenses_for_date(expense_date)

@app.post("/expenses/{expense_date}")
def add_or_update_expense(expense_date: date, expenses: List[Expense]):
    db_helper.delete_expenses_for_date(expense_date)

    for expense in expenses:
        db_helper.insert_expense(expense_date, expense.amount, expense.category, expense.notes)

    return {"message": "Expense updated successfully."}

@app.post("/analytics")
def get_analytics(date_range: DateRange):
    data = db_helper.fetch_expense_summary(date_range.start_date, date_range.end_date)
    if data is None:
        raise HTTPException(status_code=500, detail="No data found. Failed to retrieve data summary.")

    total = sum([row['total_spend'] for row in data])

    data_incl_percentage = {}

    for row in data:
        percentage = (row['total_spend'] / total * 100 if total > 0 else 0)

        data_incl_percentage[row["category"]] = {
            'total_spend': row['total_spend'],
            'percentage': percentage
        }

    return data_incl_percentage

@app.post("/analytics/trend")
def get_analytics_trend(date_range: DateRange):
    data = db_helper.fetch_monthly_exp_summary(date_range.start_date, date_range.end_date)
    if data is None:
        raise HTTPException(status_code=500, detail="No data found. Failed to retrieve data summary.")


    return data