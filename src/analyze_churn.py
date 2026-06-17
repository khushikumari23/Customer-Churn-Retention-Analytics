import csv
from collections import Counter, defaultdict
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = BASE_DIR / "data" / "customer_churn_data.csv"
REPORT_PATH = BASE_DIR / "reports" / "churn_analysis_report.md"


def load_rows():
    with DATA_PATH.open(encoding="utf-8") as file:
        return list(csv.DictReader(file))


def average(values):
    numbers = [float(value) for value in values]
    return round(sum(numbers) / len(numbers), 2) if numbers else 0


def percent(part, total):
    return round((part / total) * 100, 2) if total else 0


def group_churn(rows, key):
    groups = defaultdict(list)
    for row in rows:
        groups[row[key]].append(row)
    output = []
    for name, items in groups.items():
        churned = sum(1 for item in items if item["churned"] == "Yes")
        output.append((name, len(items), churned, percent(churned, len(items))))
    return sorted(output, key=lambda item: item[3], reverse=True)


def markdown_table(headers, rows):
    table = ["| " + " | ".join(headers) + " |"]
    table.append("|" + "|".join(["---"] * len(headers)) + "|")
    for row in rows:
        table.append("| " + " | ".join(str(value) for value in row) + " |")
    return "\n".join(table)


def main():
    rows = load_rows()
    total = len(rows)
    churned_rows = [row for row in rows if row["churned"] == "Yes"]
    active_rows = [row for row in rows if row["churned"] == "No"]
    revenue_risk = sum(float(row["revenue_risk"]) for row in rows)

    high_risk_customers = [
        row for row in rows
        if float(row["churn_probability"]) >= 0.55 and row["churned"] == "No"
    ]

    plan_table = [
        (plan, count, churned, f"{rate}%")
        for plan, count, churned, rate in group_churn(rows, "plan_type")
    ]
    contract_table = [
        (contract, count, churned, f"{rate}%")
        for contract, count, churned, rate in group_churn(rows, "contract_type")
    ]
    city_table = [
        (city, count, churned, f"{rate}%")
        for city, count, churned, rate in group_churn(rows, "city_tier")
    ]

    report = f"""# Customer Churn and Retention Analytics Report

## Executive Summary

- Total customers analyzed: {total}
- Churned customers: {len(churned_rows)} ({percent(len(churned_rows), total)}%)
- Active customers: {len(active_rows)} ({percent(len(active_rows), total)}%)
- Estimated annual revenue at risk: Rs. {round(revenue_risk, 2)}
- Average monthly charges: Rs. {average(row["monthly_charges"] for row in rows)}
- Average satisfaction score: {average(row["satisfaction_score"] for row in rows)}
- Active high-risk customers to target: {len(high_risk_customers)}

## Churn by Plan

{markdown_table(["Plan", "Customers", "Churned", "Churn Rate"], plan_table)}

## Churn by Contract

{markdown_table(["Contract", "Customers", "Churned", "Churn Rate"], contract_table)}

## Churn by City Tier

{markdown_table(["City Tier", "Customers", "Churned", "Churn Rate"], city_table)}

## Business Insights

- Monthly contract customers show higher churn risk and should be targeted for quarterly or annual upgrade offers.
- Customers with frequent support tickets and low satisfaction scores are strong retention targets.
- Payment delays are a useful early warning signal for churn risk.
- Basic plan customers need better onboarding and engagement to reduce early churn.

## Recommended Actions

- Create a retention campaign for active customers with churn probability above 55%.
- Offer annual plan discounts to monthly users with high usage and low support ticket count.
- Improve support follow-up for customers with 3 or more support tickets.
- Track churn KPIs monthly: churn rate, revenue at risk, satisfaction score, support tickets, and payment delays.
"""

    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(report, encoding="utf-8")
    print(f"Report generated at {REPORT_PATH}")


if __name__ == "__main__":
    main()
