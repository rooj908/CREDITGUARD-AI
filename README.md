# CREDITGUARD AI
## Credit Default Risk Analysis & Prediction

A real-world-style analytics project using the UCI Default of Credit Card Clients dataset.

### Dataset
- Source: UCI Machine Learning Repository
- Dataset: Default of Credit Card Clients
- 30,000 historical records and 23 explanatory features
- Historical Taiwan credit-card data from 2005
- Target: `default.payment.next.month`

**Important:** This dataset describes historical credit-card repayment outcomes. It is not a current loan application dataset and should not be treated as a production lending model.

### Project structure
- `data/` - downloaded dataset (not included in this ZIP)
- `src/` - data loading, inspection and cleaning
- `sql/` - SQL Server analysis scripts
- `models/` - saved machine-learning models
- `dashboard/` - Streamlit dashboard
- `reports/` - charts and project findings

### Setup (Windows PowerShell)
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python src/download_dataset.py
python src/inspect_data.py
```

### Attribution
I-Cheng Yeh, UCI Machine Learning Repository, "Default of Credit Card Clients".
Dataset page: https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients
