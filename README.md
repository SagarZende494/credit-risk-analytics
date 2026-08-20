# Credit Risk Analytics Platform

End-to-end credit risk analysis system combining SQL, Machine Learning, Power BI, and GenAI.

## Overview
Predicts loan default risk using a 300K+ record banking dataset (Home Credit Default Risk), with an AI-powered layer that generates plain-English underwriting summaries.

## Architecture
CSV → PostgreSQL → Python/ML (Logistic Regression, Random Forest) → Power BI Dashboard → Gemini AI Risk Summary Layer

## Key Findings
- Employment stability (years employed) and age were the strongest predictors of default risk
- Random Forest achieved ROC-AUC of 0.67; Logistic Regression caught more actual defaulters (63% recall vs 56%)
- Overall default rate in dataset: 8.07%
- Lower education levels and unemployed/maternity-leave income types showed higher default rates

## Tech Stack
SQL (PostgreSQL) | Python (pandas, scikit-learn) | Power BI (DAX) | Streamlit | Google Gemini API

## Dashboard
![Dashboard Overview](dashboard/screenshots/dashboard_overview.png)

## AI Risk Summary Demo
![App Demo](dashboard/screenshots/app_demo.png)

## How to Run
1. Clone this repo
2. Install dependencies: `pip install -r requirements.txt`
3. Set up PostgreSQL database and load data (see `sql/schema.sql`)
4. Create a `.env` file with your `GEMINI_API_KEY`
5. Run the app: `streamlit run app.py`

## Author
Sagar Laxman Zende
