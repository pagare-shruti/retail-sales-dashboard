from datetime import datetime
import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats

# 1. Load and clean
df = pd.read_excel("data.xlsx")
def fix(x):
    # date cells were read month-first, so swap day and month back
    if isinstance(x, datetime):
        return datetime(x.year, x.day, x.month)
    return datetime.strptime(x, "%d-%m-%Y")
df["Date"] = pd.to_datetime(df["Date"].map(fix))
df["Month"] = df["Date"].dt.to_period("M").astype(str)
df.to_csv("cleaned_data.csv", index=False)
print("Rows", len(df), "Range", df.Date.min().date(), df.Date.max().date())
print("Total revenue", round(df.Revenue.sum()))

# 2. Performance tracker + score (50% revenue, 30% units, 20% store rating)
g = df.groupby("Product_Subcategory").agg(Revenue=("Revenue","sum"),
      Units=("Units_Sold","sum"), Rating=("Store_Rating","mean"))
n = (g - g.min()) / (g.max() - g.min())
g["Score"] = (0.5*n.Revenue + 0.3*n.Units + 0.2*n.Rating).round(3)
g.sort_values("Score", ascending=False).to_csv("performance_score.csv")
print(g.sort_values("Score", ascending=False))

# 3. A/B style comparisons (Welch t-test on revenue per sale)
rows = []
for name, col, a, b in [("Promotion","Promotion_Applied","Yes","No"),
                        ("Customer","Customer_Type","New","Returning"),
                        ("Holiday","Holiday_Flag",1,0)]:
    x, y = df[df[col]==a].Revenue, df[df[col]==b].Revenue
    p = stats.ttest_ind(x, y, equal_var=False).pvalue
    rows.append([name, len(x), len(y), x.mean(), y.mean(), p, p < 0.05])
ab = pd.DataFrame(rows, columns=["Test","n_A","n_B","Mean_A","Mean_B","p_value","Significant"])
ab.to_csv("ab_tests.csv", index=False); print(ab.to_string())

# 4. Charts
for col, file in [("Product_Category","category"),("Region","region"),("Month","monthly")]:
    s = df.groupby(col).Revenue.sum()
    print(s.round().to_string())
    plt.figure(figsize=(10,4))
    s.plot(kind="line" if col=="Month" else "bar", title=f"Revenue by {col}")
    plt.tight_layout(); plt.savefig(f"{file}.png"); plt.close()

# 5. Forecast: average of the last 3 months, checked against the last 6 months
m = df.groupby("Month").Revenue.sum()
pred = m.rolling(3).mean().shift(1)
mape = ((m - pred).abs() / m).tail(6).mean() * 100
print("Next month forecast", round(m.tail(3).mean()), "MAPE %", round(mape,1))
