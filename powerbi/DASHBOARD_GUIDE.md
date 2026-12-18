# Power BI Dashboard Guide

## Suggested pages
1. **Executive overview:** total customers, churn rate, retained customers, monthly revenue at risk.
2. **Customer segments:** churn rate by contract, internet service, and tenure band.
3. **Retention actions:** high-risk cohorts and support-ticket patterns.

## Suggested measures
```DAX
Total Customers = DISTINCTCOUNT(customer_retention[customer_id])
Churned Customers = CALCULATE([Total Customers], customer_retention[churn] = 1)
Churn Rate = DIVIDE([Churned Customers], [Total Customers])
Revenue At Risk = CALCULATE(SUM(customer_retention[monthly_revenue]), customer_retention[churn] = 1)
Retained Customers = [Total Customers] - [Churned Customers]
```

Import `data/customer_retention.csv`. Use a consistent month/tenure definition and label the data as synthetic.
