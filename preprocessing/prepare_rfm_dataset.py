import pandas as pd
from preprocessing import clear_data as cl

df = cl.df
cutoff_date = cl.cutoff_date

df['revenue'] = (df['unitprice'] * df['quantity'])
df['revenue'] = (df['unitprice'] * df['quantity'])

history_df = df[df['invoicedate'] <= cutoff_date]
future_df = df[df['invoicedate'] > cutoff_date]

rfm_data = history_df.groupby('customerid').agg(
    Recency = ('invoicedate', 'max'),
    Frequency = ('invoiceno', 'nunique'),
    Monetary = ('revenue', 'sum'),
).reset_index()
rfm_data['days_ago'] = (
    cutoff_date - rfm_data['Recency']
).dt.days

rfm_data['R'] = pd.qcut(
    rfm_data['days_ago'].rank(method='first'),
    5, 
    labels=[5, 4, 3, 2, 1],
)
rfm_data['F'] = pd.qcut(
    rfm_data['Frequency'].rank(method='first'),
    5, 
    labels=[1, 2, 3, 4, 5],
)
rfm_data['M'] = pd.qcut(
    rfm_data['Monetary'].rank(method='first'),
    5, 
    labels=[1, 2, 3, 4, 5],
)
rfm_data[['R','F','M']] = rfm_data[['R','F','M']].astype(int)


churn_target = (
    future_df.groupby('customerid')
    .size()
    .reset_index(name='future_purchases')
)
churn_target['churn'] = 0

rfm_data = rfm_data.merge(
    churn_target[['customerid', 'churn']], 
    on='customerid', 
    how='left'
)

rfm_data['churn'] = rfm_data['churn'].fillna(1).astype(int)