"""Generate a reproducible synthetic customer retention dataset."""
from pathlib import Path
import numpy as np
import pandas as pd
rng=np.random.default_rng(21); n=3500
 tenure=rng.integers(0,73,n)
monthly=rng.choice([20,35,50,70,90,110],n)
contract=rng.choice(['Month-to-month','One year','Two year'],n,p=[.58,.24,.18])
monthly_charges=(monthly+rng.normal(0,5,n)).clip(15,130).round(2)
logit=-2.0+0.035*(72-tenure)+0.85*(contract=='Month-to-month')+0.012*(monthly_charges-60)
prob=1/(1+np.exp(-logit)); churn=rng.binomial(1,prob)
df=pd.DataFrame({'customer_id':range(1,n+1),'tenure_months':tenure,'monthly_charges':monthly_charges,'contract':contract,'internet_service':rng.choice(['Fiber','DSL','None'],n,p=[.48,.42,.10]),'support_tickets':rng.poisson(1.1,n),'monthly_revenue':monthly_charges,'churn':churn})
root=Path(__file__).resolve().parents[1]; d=root/'data'; d.mkdir(exist_ok=True); df.to_csv(d/'customer_retention.csv',index=False)
print('Generated',len(df),'synthetic customer records at',d/'customer_retention.csv')
