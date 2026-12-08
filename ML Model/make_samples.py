"""Create demo files for the Streamlit app.

Run from the project folder:  python make_samples.py
Each demo file has full machines (all their readings), so the app can calculate the average health of each machine.
"""
import os

import pandas as pd

# Change this path if your cleaned data file has a different name
HERE = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(HERE, '..', 'Data', 'Cleaned_Data', 'cleaned_manufacturing.parquet')

# (file name, number of machines, random seed)
SAMPLES = [
    ('sample_upload_4.csv', 300, 42),
]


def make_sample(df, n_machines, seed, exclude_ids):
    """Pick random machines (not in exclude_ids) and keep all their readings."""
    machine_ids = df['machine_id'].drop_duplicates()
    machine_ids = machine_ids[~machine_ids.isin(exclude_ids)]

    # The seed makes the random choice repeatable: the same seed gives the same machines
    chosen = machine_ids.sample(n_machines, random_state=seed)

    sample = df[df['machine_id'].isin(chosen)]
    return sample.sort_values(['machine_id', 'timestamp'])


df = pd.read_parquet(DATA_PATH)

# Machines that are already in the first demo file, so the new files have different machines
used_ids = set()
if os.path.exists('sample_upload.csv'):
    used_ids = set(pd.read_csv('sample_upload.csv', usecols=['machine_id'])['machine_id'])

for file_name, n_machines, seed in SAMPLES:
    sample = make_sample(df, n_machines, seed, used_ids)
    sample.to_csv(file_name, index=False)
    used_ids |= set(sample['machine_id'])      # do not use these machines again in the next file
    print(f'{file_name}: {sample["machine_id"].nunique()} machines, {len(sample)} readings')
