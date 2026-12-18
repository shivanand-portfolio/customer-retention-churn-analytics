"""Analyze churn, retention, and revenue at risk."""
from pathlib import Path
import pandas as pd
root=Path(__file__).resolve().parents[1]; d=root/'data'; out=root/'outputs'; out.mkdir(exist_ok=True)
if not (d/'customer_retention.csv').exists():
 import subprocess,sys; subprocess.run([sys.executable,str(root/'src'/'generate_data.py')],check=True)
df=pd.read_csv(d/'customer_retention.csv'); churn=df[df.churn.eq(1)]; rate=df.churn.mean()*100
print(f'Customers: {len(df):,}\nChurned: {len(churn):,}\nChurn rate: {rate:.1f}%\nMonthly revenue at risk: {churn.monthly_revenue.sum():,.2f}')
df.groupby('contract').agg(customers=('customer_id','count'),churn_rate=('churn','mean'),monthly_revenue=('monthly_revenue','sum')).assign(churn_rate_pct=lambda x:100*x.churn_rate).drop(columns='churn_rate').to_csv(out/'contract_churn.csv')
df.assign(tenure_band=pd.cut(df.tenure_months,[-1,6,12,24,48,72],labels=['0-6','7-12','13-24','25-48','49-72'])).groupby('tenure_band',observed=True).agg(customers=('customer_id','count'),churn_rate=('churn','mean')).to_csv(out/'tenure_churn.csv')
