# Manufacturing Downtime Optimization

Graduation project for the **Digital Egypt Pioneers Initiative (DEPI)** – Data Analyst Track.

An end-to-end data project on smart-factory sensor data: data cleaning and modeling, a **SQL Server data warehouse** (star schema and queries), exploratory data analysis, a **machine learning model** that estimates the health of every machine, an interactive **Streamlit app**, and a **Power BI dashboard**.

## Project components

| Component | What it does | Where |
|---|---|---|
| Data cleaning | Turns the raw readings into the cleaned dataset | `Data/` |
| Data modeling | ER diagram and star schema | `Data Modeling & ERD/`, `Star Schema & SQL Queries/` |
| SQL Server data warehouse | Fact and dimension tables, SQL queries | `Star Schema & SQL Queries/` |
| Exploratory data analysis | Distributions, relations, and insights | `Manufacturing_Analysis.ipynb` |
| Machine learning | Health score model (Linear Regression) | Notebook section **Machine Learning Modeling**, `ML Model/model.joblib` |
| Streamlit app | Upload a CSV and get a machine health report — live at https://machine-health-report.streamlit.app/ | `app.py` |
| Power BI dashboard | Interactive dashboard (3 pages), published — [open it here](https://app.fabric.microsoft.com/view?r=eyJrIjoiZDMxZDU5ZWYtNDI0MS00OGZlLTkzYzktYjMzMjMxZjVkOWZmIiwidCI6ImI5YmNmYTI2LWI2MzctNGUzMy05M2E4LTY5OWIxNGJlODNhYiIsImMiOjh9&pageName=7807a24962e7122678c1) | Power BI Service |

## Key results (machine learning)

| Item | Result |
|---|---|
| Dataset | 100,000 readings, 5,000 machines, 72 columns (cleaned) |
| Final target | `machine_health_score` (0-100) |
| Model | Linear Regression (scaled numbers + one-hot encoded text), validated with `GroupKFold` by machine |
| Score | R² = 0.80, MAE = 1.87 points (baseline MAE = 4.15) |
| LightGBM (comparison) | R² = 0.80, MAE = 1.88 (same performance, so the simpler model was chosen) |
| What the model does | Ranks every machine by predicted health, weakest first, so maintenance starts where it matters most |

Failures are rare (1.47%) in the data. The app ranks machines by predicted health — weakest first — so maintenance teams start where it matters most.

## Repository structure

```
Manufacturing_Analysis/
├── .devcontainer/                 # Dev container config (VS Code / Codespaces)
├── .streamlit/
│   └── config.toml                # app theme
├── Data/
│   ├── Raw_Data/                  # original dataset
│   └── Cleaned_Data/              # dataset after cleaning (used by the model)
├── Data Modeling & ERD/           # ERD image and draw.io file
├── ML Model/
│   ├── model.joblib               # trained model (created by the notebook)
│   ├── machine_health_report.csv  # predicted health for all 5,000 machines
│   ├── sample_upload.csv          # small demo file for the app
│   ├── sample_upload_2.csv        # extra demo files for the app
│   ├── sample_upload_3.csv
│   ├── sample_upload_4.csv
│   ├── export_predictions.py      # exports machine_health_report.csv
│   └── make_samples.py            # creates the extra demo files
├── Star Schema & SQL Queries/     # star schema image and SQL queries
├── Manufacturing_Analysis.ipynb   # data warehouse, EDA, and machine learning
├── app.py                         # Streamlit app
├── requirements.txt
└── README.md
```

## Tech stack

Python, pandas, scikit-learn (Linear Regression), LightGBM (experiments), Plotly, Streamlit, SQL Server (T-SQL, SQLAlchemy), Power BI, Jupyter Notebook.

## System requirements

- **Python 3.12 or newer** (the pinned library versions need it)
- 4 GB RAM or more
- Windows, macOS, or Linux
- Only for the SQL Server part of the notebook: SQL Server, **ODBC Driver 17 for SQL Server**, and `pip install pyodbc` (it is not in `requirements.txt` because the machine learning section and the app do not need it)

## Installation

Use a new virtual environment, so the pinned versions in `requirements.txt` are installed:

```bash
git clone https://github.com/Almostafa-Alashrey/Manufacturing_Analysis.git
cd Manufacturing_Analysis

python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS / Linux

pip install -r requirements.txt
```

`model.joblib` was saved with the versions in `requirements.txt` (scikit-learn 1.9.1). Other versions can show an `InconsistentVersionWarning` when the app starts.

## Configuration

- **SQL Server:** the connection settings (server, database, driver) are in the notebook, in the cell that creates the SQL engine (`SQL_SERVER`, `SQL_DATBASE`, `SQL_DRIVER`). Change them to match your machine.
- **Data path:** the machine learning section reads the cleaned data from `Data/Cleaned_Data/`. Make sure the file name in the notebook matches the file in this folder.
- **App theme:** `.streamlit/config.toml` (the folder name must be exactly `.streamlit`).

## How to run

### 1. Notebook
Open `Manufacturing_Analysis.ipynb` and run the cells from top to bottom.
The machine learning section starts at **Machine Learning Modeling**. It only needs the cleaned data file, so it can run without SQL Server. At the end it saves `model.joblib`.

### 2. Streamlit app
Live demo (no installation needed): https://machine-health-report.streamlit.app/

Or run it locally:
```bash
streamlit run app.py
```
Open the address shown in the terminal (usually http://localhost:8501).

## Using the app

1. Upload a CSV or Parquet file with the same columns as the cleaned dataset (or click **Try with demo data**).
2. See the fleet status, the machines that need attention first, and the weakest part of each machine.
3. Filter by factory, machine type, or status.
4. Sort the table by health score, production line, factory, or status.
5. Download the report (HTML) or the table (CSV).

**Status levels** are based on the machines used to train the model: the weakest 10% are *Needs attention*, the next 20% are *Monitor*, and the rest are *Healthy*.

## Limitations

- The dataset looks synthetic: the health columns are almost constant for each machine. The model estimates the long-term health of a machine, not sudden changes.
- The app ranks machines by health so maintenance starts with the weakest.
