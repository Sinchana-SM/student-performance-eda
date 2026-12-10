# Student Performance EDA

## Contents
- `student_performance.csv` — synthetic practice dataset (120 rows, 8 columns).
- `eda.py` — Python script that runs the requested EDA.
- `eda_observations.md` — five observations calculated from the dataset.
- `eda_narrative.md` — dataset-specific EDA narrative (approximately 200 words).
- `numeric_distributions.png` — distributions of numeric columns.
- `correlation_heatmap.png` — numeric correlation heatmap.
- `top10_categories.png` — top course category counts.

## Important
The dataset is synthetic and intended only for practice. Do not describe it as real or collected student data.

## Run
Install dependencies:
```bash
python -m pip install pandas numpy matplotlib seaborn
```

Run the analysis from this folder:
```bash
python eda.py
```

The script prints `df.describe()`, `df.info()`, `df.isnull().sum()`, and five observations. It also regenerates the three charts.

## Suggested Git workflow
From your internship repository, place these files in the appropriate task folder, inspect `git status`, then stage and commit them. Use the exact commit message requested in the task:
```bash
git add .
git commit -m "feat: eda — distributions, correlations, narrative"
git push
```
Check that you are on your feature branch before committing; do not commit directly to `main`.
