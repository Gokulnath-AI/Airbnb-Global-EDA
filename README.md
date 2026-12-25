# Airbnb Global EDA (2026)

Exploratory Data Analysis project on the **Airbnb Dataset** (`ashishjangra27/airbnb-dataset`) for a 3-member team.

## Teammate Setup

1. Clone the repository and enter the project folder:
   ```bash
   git clone https://github.com/Gokulnath-AI/Airbnb-Global-EDA.git
   cd Airbnb-Global-EDA
   ```

2. Create and activate the virtual environment:
   ```powershell
   python -m venv .venv
   # Windows PowerShell:
   .venv\Scripts\Activate.ps1
   # Linux/macOS:
   # source .venv/bin/activate
   ```

3. Install dependencies and register the Jupyter kernel:
   ```bash
   python -m pip install --upgrade pip
   pip install --upgrade -r requirements.txt
   python -m ipykernel install --user --name=airbnb-eda --display-name "Python (airbnb-eda)"
   ```

4. Add your Kaggle credentials (`~/.kaggle/access_token` or `~/.kaggle/kaggle.json`; on Linux/macOS run `chmod 600` on the file), then download the dataset:
   ```bash
   python src/download_data.py
   ```

## Team Workflow & Rules

- **One branch and one notebook per task:**
  - `task-1-collection-bias` → `notebooks/01_data_collection_and_bias.ipynb`
  - `task-2-cleaning` → `notebooks/02_cleaning_and_conversion.ipynb`
  - `task-3-missing-data` → `notebooks/03_missing_data_imputation.ipynb`
  - `task-4-features-outliers` → `notebooks/04_features_outliers_imbalance.ipynb`
- Each member must set their own `git config user.name` and `git config user.email` (an email connected to their GitHub account) and commit only their own work.
- Merge pull requests using **"Create a merge commit"**.
- **Privacy & data hygiene:** Never commit dataset files (`data/`), and never publish `host_name` values; use `host_id` instead.
