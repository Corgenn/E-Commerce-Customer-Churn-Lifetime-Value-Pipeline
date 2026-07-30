from sklearn.ensemble import RandomForestClassifier as rfc
from sklearn.model_selection import train_test_split as tts
from sklearn.metrics import accuracy_score as acc, classification_report as cr, roc_auc_score as roc
from preprocessing import prepare_rfm_dataset as rfm

x = rfm.rfm_data[['R', 'F', 'M']]
y = rfm.rfm_data['churn']

x_train, x_test, y_train, y_test = tts(
    x, 
    y, 
    random_state = 777,
    test_size = 0.1,
    stratify = y
)

random_forest = rfc(
    random_state = 777,
    n_estimators = 300,
    max_depth = 3,
    class_weight = 'balanced'
)

random_forest.fit(x_train, y_train)

results = rfm.rfm_data[['customerid', 'R', 'F', 'M']]
results['churn_probability'] = random_forest.predict_proba(x)[:,1]