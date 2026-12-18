# Customer Retention & Churn Analytics

Advanced portfolio project using **Python, PostgreSQL, and Power BI** to analyze churn, retention cohorts and monthly revenue at risk.

## Business questions
- What is the overall churn rate?
- Which contract and tenure groups show higher churn?
- How much monthly revenue is associated with churned customers?
- Which customer cohorts should retention teams investigate?

## Dataset
Generate 3,500 reproducible synthetic customer records using a fixed random seed. No real customer data is used.

## Run locally
```bash
pip install -r requirements.txt
python src/generate_data.py
python src/analyze_churn.py
```

Outputs are written to `outputs/`. PostgreSQL queries are in `sql/analysis.sql`.

## Power BI
Import `data/customer_retention.csv`. Suggested pages: Executive Overview, Customer Segments, and Retention Actions. DAX measures are documented in `powerbi/DASHBOARD_GUIDE.md`.

**Note:** This is synthetic demonstration data, not actual company performance.
