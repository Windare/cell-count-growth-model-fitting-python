# Cell Count Growth Model Fitting with Python

This project fits a logistic growth model to cell count time-series data. The aim is to estimate growth behaviour from observed cell counts and compare the fitted curve with the data.

## Questions explored

- How do cell counts change over time?
- Can a logistic growth model describe the observed pattern?
- What are the estimated growth rate and carrying capacity?

## Methods used

- Reading time-series data with Pandas
- Logistic differential equation modelling
- Parameter estimation with SciPy
- Visualization of observed and fitted values

## Repository structure

```text
├── data/raw/cell_count_data.csv
├── notebooks/01_cell_count_growth_model.ipynb
├── src/cell_count_growth_model.py
├── reports/figures/
├── reports/tables/
├── requirements.txt
└── README.md
```

## How to run

```bash
pip install -r requirements.txt
python src/cell_count_growth_model.py
```

## What I practised

This project helped me practise model fitting, time-series visualization, and writing a small Python script for reproducible analysis.
