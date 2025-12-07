# filepath: e:\MrThani\VSC\Exno4\DataSetNullValueFindReplace.py
import pandas as pd
from pathlib import Path

base = Path(__file__).parent
infile = base / "StudentIE.Csv"

# Read
try:
    df = pd.read_csv(infile)
except FileNotFoundError:
    print(f"File not found: {infile}")
    raise

# BEFORE summary
print("BEFORE - shape:", df.shape)
print("NaN count per column:\n", df.isna().sum())

# Treat pure-blank strings as missing and detect rows with any missing
df2 = df.replace(r'^\s*$', pd.NA, regex=True)
mask = df2.isna().any(axis=1)

if not mask.any():
    print("\nNo rows with missing/blank values. Nothing to replace.")
    final_df = df
else:
    # For each affected row record which columns will be filled
    filled_cols = df2.loc[mask].isna().apply(lambda s: ','.join(s[s].index.tolist()), axis=1)

    # Fill all missing with 50 (avoid chained/inplace on Series)
    df_filled = df2.fillna(99)

    # Save filled dataset (overwrite original)
    df_filled.to_csv(infile, index=False)

    # Prepare and print only replaced rows, with a column listing filled fields
    df_out = df_filled.loc[mask].copy()
    df_out.insert(0, "filled_columns", filled_cols.values)
    print("\n--- Replaced rows (only) ---")
    print(df_out.to_string(index=False))

    final_df = df_filled
    print(f"\nSaved filled dataset to: {infile}")

# AFTER summary
print("\nAFTER - shape:", final_df.shape)
print("NaN count per column:\n", final_df.isna().sum())