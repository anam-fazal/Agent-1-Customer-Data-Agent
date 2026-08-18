"""
P2P Lending Platform — Streamlit entry point.

Currently wires up Agent 1 only. Agents 2-7 will be added to the
pipeline as they're built; the UI structure (tabs for demo vs. live
application) is designed to extend to them without rework.
"""

import pandas as pd
import streamlit as st

from agents.agent1_customer_data import CustomerDataAgent

st.set_page_config(page_title="P2P Lending Platform", layout="wide")
st.title("P2P Lending Platform")
st.caption("Prototype — Agent 1 (Customer / Data Agent)")

agent1 = CustomerDataAgent()

tab_demo, tab_live = st.tabs(["Try a demo borrower", "Submit a live application"])

# ------------------------------------------------------------------
# Tab 1: demo mode — pick a row from the enriched dataset
# ------------------------------------------------------------------
with tab_demo:
    st.write("Loads a borrower from `data/loan_data_with_alt_features.csv` and runs Agent 1 on it.")
    try:
        df = pd.read_csv("data/loan_data_with_alt_features.csv")
        row_idx = st.number_input("Row index", min_value=0, max_value=len(df) - 1, value=0, step=1)
        if st.button("Build profile from this row"):
            profile = agent1.build_profile_from_row(df.iloc[row_idx])
            st.json(profile.model_dump())
    except FileNotFoundError:
        st.warning("data/loan_data_with_alt_features.csv not found. Upload it to the data/ folder.")

# ------------------------------------------------------------------
# Tab 2: live mode — a real form a real applicant would fill in
# ------------------------------------------------------------------
with tab_live:
    st.write("Simulates a new applicant submitting information directly.")
    with st.form("live_application_form"):
        col1, col2 = st.columns(2)
        with col1:
            purpose = st.selectbox(
                "Loan purpose",
                ["debt_consolidation", "credit_card", "home_improvement",
                 "small_business", "major_purchase", "educational", "other"],
            )
            annual_income = st.number_input("Annual income (PKR)", min_value=0.0, value=600000.0, step=10000.0)
            installment = st.number_input("Requested monthly installment", min_value=0.0, value=250.0)
            dti = st.number_input("Debt-to-income ratio", min_value=0.0, value=15.0)
            revol_bal = st.number_input("Revolving balance", min_value=0.0, value=5000.0)
            revol_util = st.number_input("Revolving utilization (%)", min_value=0.0, value=40.0)
        with col2:
            fico = st.number_input("FICO / credit score", min_value=300, max_value=850, value=700)
            days_with_credit_line = st.number_input("Days with credit line", min_value=0.0, value=3000.0)
            inq_last_6mths = st.number_input("Inquiries, last 6 months", min_value=0, value=0, step=1)
            delinq_2yrs = st.number_input("Delinquencies, last 2 years", min_value=0, value=0, step=1)
            pub_rec = st.number_input("Public derogatory records", min_value=0, value=0, step=1)

        submitted = st.form_submit_button("Build borrower profile")

    if submitted:
        import math
        data = {
            "purpose": purpose,
            "credit_policy": 1,
            "annual_income_log": math.log(annual_income) if annual_income > 0 else 0.0,
            "installment": installment,
            "dti": dti,
            "revol_bal": revol_bal,
            "revol_util": revol_util,
            "fico": fico,
            "days_with_credit_line": days_with_credit_line,
            "inq_last_6mths": inq_last_6mths,
            "delinq_2yrs": delinq_2yrs,
            "pub_rec": pub_rec,
        }
        profile = agent1.build_profile_from_dict(data)
        st.success("Profile created.")
        st.json(profile.model_dump())
        st.info(
            "Alternative data fields default to 0 for live applicants because "
            "no digital-wallet/utility/e-commerce data source is connected yet. "
            "Agent 3's risk score will reflect that (see data_completeness)."
        )
