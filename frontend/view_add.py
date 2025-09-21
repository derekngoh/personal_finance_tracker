import streamlit as st
from datetime import datetime, date
import requests

BASE_URL = "http://127.0.0.1:8000"
CATEGORIES = [
        "", "Rent", "Food", "Shopping", "Entertainment", "Other",
        "Transport", "Misc", "Personal Care", "Utilities"
    ]

def view_add_tab():
    selected_date = st.date_input("Select Date", datetime.now().date(), label_visibility="collapsed")
    response = requests.get(f'{BASE_URL}/expenses/{selected_date}')
    if response.status_code != 200:
        st.error(response.text)
        expenses = []
        expense_count = 0
    else:
        expenses = response.json()
        expense_count = len(expenses)
        # st.write(expenses)

    view_only = True

    with st.form(key='expense_form_view_add'):
        updated_expenses = []

        if expense_count == 0:
            st.write("No expenses found, add new entries here")
            add_empty_fields = 10
            view_only = False
        else:
            add_empty_fields = 0

        for i in range(max(expense_count, add_empty_fields)):
            if i >= expense_count:
                amount = 0.0
                category = ""
                notes = ""
            else:
                amount = expenses[i]["amount"]
                category = expenses[i]["category"]
                notes = expenses[i]["notes"]

            col1, col2, col3 = st.columns(3)
            with col1:
                if i == 0: st.text('Amount')
                amt_input = st.number_input(label='Amount', min_value=0.0, step=0.1, key=f'expense_amount_{i}', value=amount, placeholder='Enter amount', label_visibility="collapsed")
            with col2:
                if i == 0: st.text('Category')
                cat_input = st.selectbox(label='Category', options=CATEGORIES, key=f'expense_category_{i}', index=CATEGORIES.index(category), placeholder='Choose a category', label_visibility="collapsed")
            with col3:
                if i == 0: st.text('Notes')
                notes_input = st.text_input(label='Notes', value=notes, placeholder='Enter notes here', key=f'notes_{i}', label_visibility="collapsed")

            updated_expenses.append({
                "amount": amt_input,
                "category": cat_input,
                "notes": notes_input,
            })

        if view_only:
            submit_button = st.form_submit_button(label='Submit', disabled=view_only)
        else:
            submit_button = st.form_submit_button(label='Submit')

        if submit_button:
            filtered_expenses = [exp for exp in updated_expenses if exp['amount']>0]
            resp = requests.post(f'{BASE_URL}/expenses/{selected_date}', json=filtered_expenses)

            if resp.status_code != 200:
                st.error(resp.text)
            else:
                st.success("Expense updated successfully.")