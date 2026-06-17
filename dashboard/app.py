from pathlib import Path

import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = BASE_DIR / "data" / "customer_churn_data.csv"

df = pd.read_csv(DATA_PATH)

total_customers = len(df)
churned_customers = int((df["churned"] == "Yes").sum())
churn_rate = round(churned_customers / total_customers * 100, 2)
revenue_risk = round(df["revenue_risk"].sum(), 2)
avg_satisfaction = round(df["satisfaction_score"].mean(), 2)

plan_churn = (
    df.groupby("plan_type")
    .agg(customers=("customer_id", "count"), churned=("churned", lambda x: (x == "Yes").sum()))
    .reset_index()
)
plan_churn["churn_rate"] = round(plan_churn["churned"] / plan_churn["customers"] * 100, 2)

contract_churn = (
    df.groupby("contract_type")
    .agg(customers=("customer_id", "count"), churned=("churned", lambda x: (x == "Yes").sum()))
    .reset_index()
)
contract_churn["churn_rate"] = round(contract_churn["churned"] / contract_churn["customers"] * 100, 2)

revenue_by_plan = df.groupby("plan_type", as_index=False)["revenue_risk"].sum()

fig_plan = px.bar(
    plan_churn.sort_values("churn_rate", ascending=False),
    x="plan_type",
    y="churn_rate",
    text="churn_rate",
    title="Churn Rate by Plan Type",
    labels={"plan_type": "Plan", "churn_rate": "Churn Rate (%)"},
)
fig_contract = px.bar(
    contract_churn.sort_values("churn_rate", ascending=False),
    x="contract_type",
    y="churn_rate",
    text="churn_rate",
    title="Churn Rate by Contract Type",
    labels={"contract_type": "Contract", "churn_rate": "Churn Rate (%)"},
)
fig_scatter = px.scatter(
    df.sample(1200, random_state=42),
    x="satisfaction_score",
    y="churn_probability",
    color="churned",
    size="monthly_charges",
    hover_data=["customer_id", "plan_type", "support_tickets", "payment_delays"],
    title="Satisfaction Score vs Churn Probability",
    labels={"satisfaction_score": "Satisfaction Score", "churn_probability": "Churn Probability"},
)
fig_revenue = px.pie(
    revenue_by_plan,
    names="plan_type",
    values="revenue_risk",
    title="Revenue at Risk by Plan Type",
)

app = Dash(__name__)
app.title = "Customer Churn Analytics"


def metric_card(label, value):
    return html.Div(
        className="metric-card",
        children=[html.Span(label), html.Strong(value)],
    )


app.layout = html.Div(
    className="page",
    children=[
        html.Header(
            children=[
                html.H1("Customer Churn & Retention Analytics Dashboard"),
                html.P("Python, Pandas, SQL-style analysis, Dash and Plotly portfolio project"),
            ]
        ),
        html.Section(
            className="metrics",
            children=[
                metric_card("Total Customers", f"{total_customers:,}"),
                metric_card("Churn Rate", f"{churn_rate}%"),
                metric_card("Revenue at Risk", f"Rs. {revenue_risk:,.0f}"),
                metric_card("Avg Satisfaction", avg_satisfaction),
            ],
        ),
        html.Section(
            className="grid",
            children=[
                dcc.Graph(figure=fig_plan),
                dcc.Graph(figure=fig_contract),
                dcc.Graph(figure=fig_scatter),
                dcc.Graph(figure=fig_revenue),
            ],
        ),
    ],
)

app.index_string = """
<!DOCTYPE html>
<html>
    <head>
        {%metas%}
        <title>{%title%}</title>
        {%favicon%}
        {%css%}
        <style>
            body { margin: 0; font-family: Arial, sans-serif; background: #f6f8fb; color: #172033; }
            .page { padding: 28px 42px; }
            header { margin-bottom: 18px; }
            h1 { margin: 0 0 6px; color: #1f4e79; }
            p { margin: 0; color: #5c6678; }
            .metrics { display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; margin: 22px 0; }
            .metric-card { background: white; border: 1px solid #d9e2f3; border-radius: 8px; padding: 16px; }
            .metric-card span { display: block; color: #5c6678; font-size: 14px; }
            .metric-card strong { display: block; margin-top: 8px; font-size: 26px; }
            .grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; }
            .js-plotly-plot { background: white; border-radius: 8px; border: 1px solid #d9e2f3; }
            @media (max-width: 900px) { .metrics, .grid { grid-template-columns: 1fr; } .page { padding: 18px; } }
        </style>
    </head>
    <body>
        {%app_entry%}
        <footer>{%config%}{%scripts%}{%renderer%}</footer>
    </body>
</html>
"""

if __name__ == "__main__":
    app.run(debug=True)
