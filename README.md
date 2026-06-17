# Customer Churn and Retention Analytics Dashboard

Industry-style data analytics portfolio project for fresher Data Analyst / Business Analyst roles.

## Project Objective

To analyze customer churn patterns, identify high-risk customers, estimate revenue at risk, and recommend retention actions using Python, SQL-style analysis, Pandas, and a Dash/Plotly dashboard.

## Tools and Skills Used

- Python
- Pandas
- NumPy-style analytical logic
- SQL
- Excel/CSV
- Dash
- Plotly
- KPI Reporting
- Dashboarding
- Business Insights

## Dataset

The project uses a synthetic but realistic customer dataset with 8,000 records.

Key columns:

- customer_id
- tenure_months
- plan_type
- city_tier
- contract_type
- monthly_charges
- usage_hours
- support_tickets
- payment_delays
- satisfaction_score
- churn_probability
- churned
- revenue_risk

## Project Files

- `data/customer_churn_data.csv` - customer churn dataset
- `src/generate_customer_data.py` - creates the dataset
- `src/analyze_churn.py` - performs KPI and segment analysis
- `sql/churn_analysis_queries.sql` - SQL queries for churn analysis
- `dashboard/app.py` - Dash/Plotly dashboard
- `reports/churn_analysis_report.md` - business insights and recommendations
- `requirements.txt` - Python dependencies

## Key Analysis Performed

- Overall churn rate and active customer count
- Annual revenue at risk
- Churn rate by plan type
- Churn rate by contract type
- Churn patterns by city tier
- Impact of support tickets and payment delays on churn probability
- High-risk active customer identification for retention campaign

## Dashboard Views

- KPI cards for customers, churn rate, revenue at risk, and satisfaction score
- Churn rate by plan type
- Churn rate by contract type
- Satisfaction score vs churn probability
- Revenue at risk by plan type

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Generate dataset:

```bash
python src/generate_customer_data.py
```

Generate analysis report:

```bash
python src/analyze_churn.py
```

Run dashboard:

```bash
python dashboard/app.py
```

## Business Insights

- Monthly contract customers have higher churn risk than annual customers.
- Customers with multiple support tickets and low satisfaction scores are strong retention targets.
- Payment delays can act as an early churn warning signal.
- Revenue at risk should be tracked by plan type to prioritize retention campaigns.

## Resume Project Title

**Customer Churn and Retention Analytics Dashboard | Python, Pandas, SQL, Dash, Plotly**

## Resume Bullets

- Analyzed 8,000 customer records to identify churn patterns, high-risk customers, revenue at risk, and retention opportunities.
- Cleaned and transformed customer data using Python and Pandas, including tenure, plan type, contract type, support tickets, payment delays, satisfaction score, and churn status.
- Built SQL queries to calculate churn rate, revenue at risk, segment-wise churn, support-ticket impact, and high-risk active customers.
- Created an interactive Dash/Plotly dashboard to visualize churn KPIs, plan-wise churn, contract-wise churn, revenue risk, and customer satisfaction trends.
- Generated business recommendations for retention campaigns, annual plan upgrades, and support follow-up actions.
