import pandas as pd

# Load ──────────────────────────────────────────────────────
df = pd.read_csv("data/messy_sales.csv")
print("Raw shape:", df.shape)

# ── Inspect ───────────────────────────────────────────────────
df.info()
print("\nMissing values:\n", df.isnull().sum())

# ── Fix column names ──────────────────────────────────────────
df.columns = df.columns.str.lower().str.replace(" ", "_")
print("\nCleaned columns:", df.columns.tolist())

# ── Handle missing values ─────────────────────────────────────
# Drop rows with no order_id or order_date (no way to place the order)
before = len(df)
df = df.dropna(subset=["order_id", "order_date"])
print(f"Dropped {before - len(df)} rows missing order_id or order_date")

# Fill missing quantity_sold with mean (low % missing, aggregate analysis)
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())

# ── Fix types ─────────────────────────────────────────────────
df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False)
df["unit_price"] = df["unit_price"].str.replace(",", "", regex=False).astype(float)
df["quantity_sold"] = df["quantity_sold"].astype(int)
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
bad_dates = df["order_date"].isnull().sum()
print(f"Unparseable dates: {bad_dates}")

# ── Check duplicates ──────────────────────────────────────────
print(f"Duplicate rows: {df.duplicated().sum()}")
df = df.drop_duplicates()

# ── Add revenue (Module 15 groups and charts it) ──────────────
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

# ── Describe ──────────────────────────────────────────────────
print("\nDescriptive stats after cleaning:")
print(df.describe())

# ── Save ──────────────────────────────────────────────────────
df.to_csv("data/clean_sales.csv", index=False)
print("\nSaved clean_sales.csv")