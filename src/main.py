from src import randomforest as rf
from src import bg_nbd as bg_nbd

randomforest_results = rf.results
bg_nbd_results = bg_nbd.results

customers = randomforest_results.merge(
    bg_nbd_results,
    on='customerid',
    how="left"
)

customers['risk'] = customers['churn_probability'].apply(
    lambda x: "high" if x >= 0.5 else "low"
)

customers['activity'] = customers['predicted_purchases'].apply(
    lambda x: 'high' if x >= 0.5 else 'low'
)

def segment_customers(row):
    segments = {
        ('high', 'high'): 'Risk',
        ('high', 'low'): 'Lost Cause',
        ('low', 'high'): 'Champion',
        ('low', 'low'): 'Loyal',
    }
    return segments[(row['risk'], row['activity'])]

customers['segments'] = customers.apply(segment_customers, axis=1)

print(customers[['customerid', 'risk', 'activity', 'segments']])
