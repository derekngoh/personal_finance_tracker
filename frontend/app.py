import streamlit as st
from view_add import view_add_tab
from update_delete import update_delete_tab
from analytics_cat_total_ui import analytics_cat_total_tab
from analytics_trend_ui import analytics_trend_tab

st.title("Personal Finance Tracker")

tab1, tab2, tab3, tab4 = st.tabs(["View/Add", "Update/Delete", "Category Total", "Trend"])

with tab1:
    view_add_tab()

with tab2:
    update_delete_tab()

with tab3:
    analytics_cat_total_tab()

with tab4:
    analytics_trend_tab()