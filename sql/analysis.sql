-- Overall churn and monthly recurring revenue at risk
SELECT COUNT(*) customers,SUM(churn) churned,ROUND(100.0*AVG(churn),2) churn_rate_pct,ROUND(SUM(monthly_revenue) FILTER (WHERE churn=1),2) monthly_revenue_at_risk FROM customer_retention;

-- Churn by contract type
SELECT contract,COUNT(*) customers,ROUND(100.0*AVG(churn),2) churn_rate_pct,ROUND(SUM(monthly_revenue) FILTER (WHERE churn=1),2) revenue_at_risk FROM customer_retention GROUP BY contract ORDER BY churn_rate_pct DESC;

-- Tenure cohorts
SELECT CASE WHEN tenure_months<=6 THEN '0-6' WHEN tenure_months<=12 THEN '7-12' WHEN tenure_months<=24 THEN '13-24' WHEN tenure_months<=48 THEN '25-48' ELSE '49-72' END tenure_band,COUNT(*) customers,ROUND(100.0*AVG(churn),2) churn_rate_pct FROM customer_retention GROUP BY 1 ORDER BY MIN(tenure_months);

-- Rank contract groups by churn risk
SELECT contract,churn_rate,DENSE_RANK() OVER(ORDER BY churn_rate DESC) risk_rank FROM (SELECT contract,AVG(churn::int) churn_rate FROM customer_retention GROUP BY contract) s;
