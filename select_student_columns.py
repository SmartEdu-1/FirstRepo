import pandas as pd
from pathlib import Path

base = Path(__file__).parent
infile = base / "StudentIE.Csv"
outfile_selected = base / "StudentIE_selected.csv"
outfile_filled = base / "StudentIE_filled.Csv"

keep = ["NCNO", "SEMESTER", "REGNO", "NAME", "IM01", "IM02", "IM03"]

df = pd.read_csv(infile)

# BEFORE: show IM07 null count and first 5 rows
print("--- BEFORE ---")
print("Shape:", df.shape)
print("IM07 nulls:", df["IM07"].isna().sum())
print(df.head(5).to_string(index=False))

# Fill IM07 missing values with 10 (handles NaN and empty strings)
df["IM07"] = df["IM07"].replace("", pd.NA)
filled_count = df["IM07"].isna().sum()
df["IM07"].fillna(10, inplace=True)
filled_now = (df["IM07"] == 10).sum()

print(f"Filled IM07 empty/NaN -> 10. Count now with value 10: {filled_now}")

# Save full dataset with IM07 filled (does not overwrite original unless desired)
df.to_csv(outfile_filled, index=False)

# Select required columns and save
available = [c for c in keep if c in df.columns]
df_selected = df[available]
df_selected.to_csv(outfile_selected, index=False)

# AFTER: show selected file preview
print("\n--- AFTER (selected) ---")
print("Selected shape:", df_selected.shape)
print(df_selected.head(10).to_string(index=False))

print(f"\nSaved {len(df_selected)} rows with columns {available} to {outfile_selected}")