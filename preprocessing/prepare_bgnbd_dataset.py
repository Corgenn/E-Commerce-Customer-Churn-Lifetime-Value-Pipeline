import pandas as pd
from preprocessing import clear_data as cl

df = cl.df
cutoff_date = cl.cutoff_date

history_df = df[df['invoicedate'] <= cutoff_date]

bgnbd_data = history_df.groupby('customerid').agg(
    Recency = ('invoicedate', 'max'),
    Frequency = ('invoiceno', 'nunique'),
    start_data = ('invoicedate', 'min'),
).reset_index()

bgnbd_data['Frequency'] = ( bgnbd_data['Frequency'] - 1 )
bgnbd_data = bgnbd_data[bgnbd_data['Frequency'] > 0]

observation_date = history_df['invoicedate'].max()
bgnbd_data['Recency'] = (
    bgnbd_data['Recency'] - bgnbd_data['start_data']
).dt.days

bgnbd_data['T'] = (
    observation_date - bgnbd_data['start_data']
).dt.days