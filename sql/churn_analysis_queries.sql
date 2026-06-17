-- Customer Churn and Retention Analytics SQL Queries
-- Load customer_churn_data.csv into a table named customer_churn.

-- 1. Overall churn KPI summary
SELECT
  COUNT(*) AS total_customers,
  COUNT(*) FILTER (WHERE churned = 'Yes') AS churned_customers,
  ROUND(COUNT(*) FILTER (WHERE churned = 'Yes') * 100.0 / COUNT(*), 2) AS churn_rate_percent,
  ROUND(SUM(revenue_risk), 2) AS annual_revenue_at_risk,
  ROUND(AVG(monthly_charges), 2) AS avg_monthly_charges,
  ROUND(AVG(satisfaction_score), 2) AS avg_satisfaction_score
FROM customer_churn;

-- 2. Churn rate by plan type
SELECT
  plan_type,
  COUNT(*) AS total_customers,
  COUNT(*) FILTER (WHERE churned = 'Yes') AS churned_customers,
  ROUND(COUNT(*) FILTER (WHERE churned = 'Yes') * 100.0 / COUNT(*), 2) AS churn_rate_percent
FROM customer_churn
GROUP BY plan_type
ORDER BY churn_rate_percent DESC;

-- 3. Churn rate by contract type
SELECT
  contract_type,
  COUNT(*) AS total_customers,
  COUNT(*) FILTER (WHERE churned = 'Yes') AS churned_customers,
  ROUND(COUNT(*) FILTER (WHERE churned = 'Yes') * 100.0 / COUNT(*), 2) AS churn_rate_percent
FROM customer_churn
GROUP BY contract_type
ORDER BY churn_rate_percent DESC;

-- 4. High-risk active customers for retention campaign
SELECT
  customer_id,
  plan_type,
  contract_type,
  monthly_charges,
  support_tickets,
  payment_delays,
  satisfaction_score,
  churn_probability
FROM customer_churn
WHERE churned = 'No'
  AND churn_probability >= 0.55
ORDER BY churn_probability DESC, monthly_charges DESC;

-- 5. Revenue risk by plan type
SELECT
  plan_type,
  ROUND(SUM(revenue_risk), 2) AS revenue_at_risk
FROM customer_churn
GROUP BY plan_type
ORDER BY revenue_at_risk DESC;

-- 6. Support-ticket impact on churn
SELECT
  support_tickets,
  COUNT(*) AS customers,
  COUNT(*) FILTER (WHERE churned = 'Yes') AS churned_customers,
  ROUND(AVG(churn_probability), 3) AS avg_churn_probability
FROM customer_churn
GROUP BY support_tickets
ORDER BY support_tickets;

-- 7. Payment-delay impact on churn
SELECT
  payment_delays,
  COUNT(*) AS customers,
  COUNT(*) FILTER (WHERE churned = 'Yes') AS churned_customers,
  ROUND(AVG(churn_probability), 3) AS avg_churn_probability
FROM customer_churn
GROUP BY payment_delays
ORDER BY payment_delays;
