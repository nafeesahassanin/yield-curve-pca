# import modules
import pandas as pd
import matplotlib.pyplot as plt

# FRED series code

SERIES = {"DGS1MO": "1M", "DGS3MO": "3M", "DGS6MO": "6M", "DGS1": "1Y", "DGS2": "2Y", "DGS3": "3Y", 
          "DGS5": "5Y", "DGS7": "7Y", "DGS10": "10Y", "DGS20": "20Y", "DGS30": "30Y"}

START = "2010-01-01"

url = ("https://fred.stlouisfed.org/graph/fredgraph.csv?id="
       + ",".join(SERIES) + f"&cosd={START}")
raw = pd.read_csv(url, index_col=0, parse_dates=True, na_values=".")
raw.index.name = "Date"
raw = raw.loc[START:]
print(len(raw), raw.index[0])

yields = raw.rename(columns=SERIES).dropna(how="all")

print("Missing values by maturity:")
print(yields.isna().sum())

yields = yields.dropna()
yields.to_csv("data/yields.csv")

print(f"\nShape: {yields.shape}")
print(yields.head())
print(yields.tail())

# plot using different dates
dates = ["2019-12-31", "2021-12-31", "2023-12-31", yields.index[-1]]
fig, ax = plt.subplots(figsize=(8, 4))
for date in dates:
    row = yields.loc[:date].iloc[-1]
    ax.plot(range(len(row)), row.values, marker="o", label=(row.name.date()))
ax.set_xticks(range(len(yields.columns)), yields.columns)
ax.set_ylabel("Yield (%)")
ax.set_title("US Treasury Yield Curve")
ax.legend()

plt.tight_layout()
plt.show()

