# Export predicted health per machine (for the Power BI model-trust scatter)
# Output: machine_health_report.csv  (machine_id, predicted_health - one row per machine)

import os
import joblib
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(HERE, 'model.joblib')
DATA_PATH = os.path.join(HERE, '..', 'Data', 'Cleaned_Data', 'cleaned_manufacturing.parquet')

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError('Model not found: ' + MODEL_PATH)
if not os.path.exists(DATA_PATH):
    raise FileNotFoundError('Data not found: ' + DATA_PATH)
model_path = MODEL_PATH
data_path = DATA_PATH
print('Model:', model_path)
print('Data:', data_path)

# --- same column groups as app.py / the notebook ---
id_cols = ['monitoring_id', 'machine_id', 'timestamp', 'date_stamp', 'time_stamp', 'last_maintenance_date']
leak_cols = ['failure_type', 'remaining_useful_life_hours', 'machine_failure']
health_cols = ['bearing_health', 'motor_health', 'pump_health',
               'hydraulic_health', 'electrical_health', 'cooling_system_health']
anomaly_cols = ['temperature_anomaly_score', 'vibration_anomaly_score', 'pressure_anomaly_score',
                'electrical_anomaly_score', 'energy_anomaly_score']
derived_cols = health_cols + anomaly_cols + ['machine_health_score']

# --- predict every reading, then average per machine ---
model_info = joblib.load(model_path)
data = pd.read_parquet(data_path)
X = data.drop(columns=id_cols + leak_cols + derived_cols + ['model'], errors='ignore')
data['predicted_health'] = model_info['model'].predict(X[model_info['features']])

report = data.groupby('machine_id')['predicted_health'].mean().reset_index()
report['predicted_health'] = report['predicted_health'].round(1)
report.to_csv('machine_health_report.csv', index=False)
print(f'Done: {len(report)} machines -> machine_health_report.csv')
