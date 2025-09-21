import streamlit as st
from datetime import datetime, date
import requests
import pandas as pd

BASE_URL = "http://127.0.0.1:8000"

def analytics_cat_total_tab():
    col1, col2 = st.columns(2)

    with col1:
        start_date = st.date_input("Start Date", datetime.now().date())

    with col2:
        end_date = st.date_input("End Date", datetime.now().date())

    if st.button("Get Analytics"):
        payload = {
            "start_date": start_date.strftime("%Y-%m-%d"),
            "end_date": end_date.strftime("%Y-%m-%d"),
        }
        resp = requests.post(f'{BASE_URL}/analytics', json=payload)
        resp = resp.json()

        data = {
            "categories": list(resp.keys()),
            "total_expenses": [resp[key]['total_spend']for key in resp.keys()],
            "percentage": [resp[key]['percentage'] for key in resp.keys()],
        }

        data = pd.DataFrame(data)
        data_sorted = data.sort_values(by="percentage", ascending=False)

        st.title('Analytics - Category Breakdown')
        st.bar_chart(data=data_sorted.set_index('categories')["percentage"])

        data_sorted['total_expenses'] = data_sorted['total_expenses'].map("{:.2f}".format)
        data_sorted['percentage'] = data_sorted['percentage'].map("{:.1f}".format)
        st.table(data_sorted)

        return data