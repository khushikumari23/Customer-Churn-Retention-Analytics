import csv
import random
from pathlib import Path

random.seed(42)

BASE_DIR = Path(__file__).resolve().parents[1]
OUTPUT_PATH = BASE_DIR / "data" / "customer_churn_data.csv"

PLANS = ["Basic", "Standard", "Premium", "Enterprise"]
CITY_TIERS = ["Tier 1", "Tier 2", "Tier 3"]
PAYMENT_METHODS = ["UPI", "Credit Card", "Debit Card", "Net Banking", "Wallet"]
CONTRACTS = ["Monthly", "Quarterly", "Annual"]
ACQUISITION_CHANNELS = ["Organic", "Referral", "Paid Ads", "Partner", "Email Campaign"]


def clamp(value, lower, upper):
    return max(lower, min(upper, value))


def churn_probability(row):
    probability = 0.12
    if row["contract_type"] == "Monthly":
        probability += 0.13
    if row["support_tickets"] >= 4:
        probability += 0.16
    if row["payment_delays"] >= 3:
        probability += 0.12
    if row["satisfaction_score"] <= 5:
        probability += 0.18
    if row["tenure_months"] < 8:
        probability += 0.08
    if row["plan_type"] == "Basic":
        probability += 0.05
    if row["monthly_charges"] > 2500:
        probability += 0.04
    if row["usage_hours"] > 80 and row["support_tickets"] <= 1:
        probability -= 0.08
    if row["contract_type"] == "Annual":
        probability -= 0.10
    return clamp(probability, 0.03, 0.82)


def build_customer(index):
    plan = random.choices(PLANS, weights=[0.35, 0.36, 0.22, 0.07], k=1)[0]
    city_tier = random.choices(CITY_TIERS, weights=[0.45, 0.35, 0.20], k=1)[0]
    contract = random.choices(CONTRACTS, weights=[0.56, 0.22, 0.22], k=1)[0]
    tenure = random.randint(1, 48)
    support_tickets = random.choices(range(0, 8), weights=[24, 22, 18, 13, 9, 6, 5, 3], k=1)[0]
    payment_delays = random.choices(range(0, 6), weights=[38, 24, 17, 11, 6, 4], k=1)[0]

    base_charge = {"Basic": 699, "Standard": 1199, "Premium": 1999, "Enterprise": 3499}[plan]
    monthly_charges = round(base_charge + random.uniform(-120, 280), 2)
    usage_hours = round(random.uniform(8, 125), 1)

    satisfaction = 8
    satisfaction -= support_tickets * 0.45
    satisfaction -= payment_delays * 0.25
    satisfaction += 0.5 if contract == "Annual" else 0
    satisfaction += random.uniform(-1.2, 1.0)
    satisfaction_score = round(clamp(satisfaction, 1, 10), 1)

    row = {
        "customer_id": f"CUST-{100000 + index}",
        "tenure_months": tenure,
        "plan_type": plan,
        "city_tier": city_tier,
        "contract_type": contract,
        "monthly_charges": monthly_charges,
        "usage_hours": usage_hours,
        "support_tickets": support_tickets,
        "payment_delays": payment_delays,
        "satisfaction_score": satisfaction_score,
        "payment_method": random.choice(PAYMENT_METHODS),
        "acquisition_channel": random.choice(ACQUISITION_CHANNELS),
    }
    row["churn_probability"] = round(churn_probability(row), 3)
    row["churned"] = "Yes" if random.random() < row["churn_probability"] else "No"
    row["revenue_risk"] = round(row["monthly_charges"] * 12 if row["churned"] == "Yes" else 0, 2)
    return row


def main():
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    rows = [build_customer(index) for index in range(1, 8001)]

    with OUTPUT_PATH.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    print(f"Generated {len(rows)} customer records at {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
