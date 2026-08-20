import streamlit as st
import pandas as pd
import os
from dotenv import load_dotenv
import google.generativeai as genai

# Setup
load_dotenv(".env")
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-3.6-flash")

st.set_page_config(page_title="Credit Risk Analyzer", layout="centered")
st.title("🏦 Credit Risk Analyzer")
st.caption("AI-powered risk summary generator built on a Random Forest credit default model")

@st.cache_data
def load_data():
    return pd.read_csv("data/processed/application_with_predictions.csv")

df = load_data()

def generate_risk_summary(row):
    prompt = f"""
    You are a credit risk analyst. Given this applicant's data, write a 2-3 sentence
    plain-English risk summary and a clear recommendation (Approve / Decline / Review).

    Income: {row['AMT_INCOME_TOTAL']}
    Loan Amount: {row['AMT_CREDIT']}
    Loan-to-Income Ratio: {row['LOAN_TO_INCOME_RATIO']}
    Predicted Default Risk: {row['predicted_risk_score']}%
    Years Employed: {row['YEARS_EMPLOYED']}
    """
    response = model.generate_content(prompt)
    return response.text

applicant_id = st.selectbox("Select Applicant ID", df['SK_ID_CURR'].head(500))
row = df[df['SK_ID_CURR'] == applicant_id].iloc[0]

col1, col2, col3 = st.columns(3)
col1.metric("Predicted Risk Score", f"{row['predicted_risk_score']}%")
col2.metric("Income", f"₹{row['AMT_INCOME_TOTAL']:,.0f}")
col3.metric("Loan Amount", f"₹{row['AMT_CREDIT']:,.0f}")

if st.button("Generate AI Risk Summary"):
    with st.spinner("Analyzing..."):
        summary = generate_risk_summary(row)
        st.markdown(summary)