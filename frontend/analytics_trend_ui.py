import streamlit as st
from datetime import datetime, date
import requests
import pandas as pd

BASE_URL = "http://127.0.0.1:8000"

def analytics_trend_tab():
    col1, col2 = st.columns(2)

    with col1:
        start_date = st.date_input("Start Date", datetime.now().date(), key="start_date_trend")

    with col2:
        end_date = st.date_input("End Date", datetime.now().date(), key="end_date_trend")

    if st.button("Get Trend"):
        payload = {
            "start_date": start_date.strftime("%Y-%m-%d"),
            "end_date": end_date.strftime("%Y-%m-%d"),
        }
        resp = requests.post(f'{BASE_URL}/analytics/trend', json=payload)
        resp = resp.json()

        data = {
            "Date": [item['month_year'] for item in resp],
            "Total_expenses": [round(item['total_amt'], -3) for item in resp],
        }

        df = pd.DataFrame(data).set_index('Date')

        df['Total_expenses'] = df['Total_expenses'].astype(int)

        st.title("Expense Trend Over Time")
        st.line_chart(df)

        st.write(df)