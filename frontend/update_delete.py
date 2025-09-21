import streamlit as st
from datetime import datetime, date
import requests

BASE_URL = "http://127.0.0.1:8000"
CATEGORIES = [
        "", "Rent", "Food", "Shopping", "Entertainment", "Other",
        "Transport", "Misc", "Personal Care", "Utilities"
    ]

def update_delete_tab():
    selected_date = st.date_input("Select_Date", datetime.now().date(), label_visibility="collapsed")
    response = requests.get(f'{BASE_URL}/expenses/{selected_date}')
    if response.status_code != 200:
        st.error(response.text)
        expenses = []
        expense_count = 0
    else:
        expenses = response.json()
        expense_count = len(expenses)
        # st.write(expenses)

    if expense_count == 0:
        return st.write("No record of expenses to update or delete.")

    with st.form(key='expense_form_upd_del'):
        updated_expenses = []

        for i in range(expense_count):

            amount = expenses[i]["amount"]
            category = expenses[i]["category"]
            notes = expenses[i]["notes"]

            col1, col2, col3 = st.columns(3)

            with col1:
                if i == 0: st.text('Amount')
                amt_input = st.number_input(label='Amount', min_value=0.0, step=0.1, key=f'exp_amount_{i}',
                                            value=amount, placeholder='Enter amount', label_visibility="collapsed")
            with col2:
                if i == 0: st.text('Category')
                cat_input = st.selectbox(label='Category', options=CATEGORIES, key=f'exp_category_{i}',
                                         index=CATEGORIES.index(category), placeholder='Choose a category',
                                         label_visibility="collapsed")
            with col3:
                if i == 0: st.text('Notes')
                notes_input = st.text_input(label='Notes', value=notes, placeholder='Enter notes here',
                                            key=f'note_{i}', label_visibility="collapsed")

            updated_expenses.append({
                "amount": amt_input,
                "category": cat_input,
                "notes": notes_input,
            })

        butt_col1, butt_col2 = st.columns(2)

        with butt_col1:
            submit_button = st.form_submit_button(label='Submit')
            if submit_button:
                filtered_expenses = [exp for exp in updated_expenses if exp['amount'] > 0]
                resp = requests.post(f'{BASE_URL}/expenses/{selected_date}', json=filtered_expenses)

                if resp.status_code != 200:
                    st.error(resp.text)
                else:
                    st.success("Expense updated successfully.")

        with butt_col2:
            delete_button = st.form_submit_button(label='Delete All Entries')
            if delete_button:
                resp = requests.delete(f'{BASE_URL}/expenses/{selected_date}')
                if resp.status_code != 200:
                    st.error(resp.text)
                else:
                    st.success("Expense deleted successfully.")