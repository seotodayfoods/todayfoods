import pandas as pd

SHEET_URL = "https://docs.google.com/spreadsheets/d/e/2PACX-1vSsavCADkoO2Xdonw3Q2hN6INMhznmuqaGcrGjgLhs5GTioOo9SlD-hfwXZvGoIr3ijj3BZmzxmSVge/pub?output=csv"
df = pd.read_csv(SHEET_URL, dtype=str)
df.to_parquet("data.parquet", index=False)
