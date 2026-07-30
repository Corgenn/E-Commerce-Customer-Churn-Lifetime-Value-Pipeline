import pandas as pd
from lifetimes import BetaGeoFitter as bgf
from preprocessing import prepare_bgnbd_dataset as bgnbd

bgf = bgf()

bgnbd_data = bgnbd.bgnbd_data[['customerid', 'Frequency', 'Recency', 'T']]
results = bgnbd_data[['customerid']]

bgf.fit(
    bgnbd_data['Frequency'],
    bgnbd_data['Recency'],
    bgnbd_data['T']
)

results['predicted_purchases'] = bgf.predict(
    30,
    bgnbd_data['Frequency'],
    bgnbd_data['Recency'],
    bgnbd_data['T']
)