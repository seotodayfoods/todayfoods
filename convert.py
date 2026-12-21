import pandas as pd

SHEET_URL = "DÁN_LINK_GOOGLE_SHEETS_CSV_CỦA_BẠN_VÀO_ĐÂY"
df = pd.read_csv(SHEET_URL, dtype=str)
df.to_parquet("data.parquet", index=False)
