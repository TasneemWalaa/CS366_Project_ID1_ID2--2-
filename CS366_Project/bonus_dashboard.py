# Bonus - Weekly Business Dashboard (pandas + matplotlib)
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

print("=" * 55)
print("BONUS - WEEKLY BUSINESS DASHBOARD")
print("=" * 55)

# ---------------- B1. Load and clean ----------------
print("\nB1. Load and clean the data")
df = pd.read_csv(Path(__file__).with_name("week_orders.csv"))
print("a. Shape:", df.shape)
print(df.head(5).to_string())
print("\n   Missing values in each column:")
print(df.isnull().sum())

# b. remove duplicates, fix district names
df = df.drop_duplicates()
df["district"] = df["district"].str.strip().str.title()
print("\nb. After removing duplicates, shape:", df.shape)
print("   District names now:", sorted(df["district"].unique()))

# c. fill missing price with the median price of orders with the same number of items
df["price_egp"] = df["price_egp"].fillna(df.groupby("items")["price_egp"].transform("median"))
print("\nc. Shape after cleaning:", df.shape)
print("   Missing prices left:", df["price_egp"].isnull().sum())

# ---------------- B2. Analyse with pandas ----------------
print("\nB2. Analysis")
# a. new columns
df["late"] = (df["delivery_minutes"] > 40).astype(int)
df["day"] = pd.to_datetime(df["date"]).dt.day_name()
df["hour"] = df["time"].str.split(":").str[0].astype(int)

# b. groupby
day_order = ["Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
revenue_day = df.groupby("day")["price_egp"].sum().reindex(day_order).dropna()
print("\nb. Revenue for each day (EGP):")
print(revenue_day)

orders_hour = df.groupby("hour").size()
print("\n   Number of orders for each hour:")
print(orders_hour)

district_stats = df.groupby("district").agg(
    orders=("order_id", "count"),
    avg_delivery_min=("delivery_minutes", "mean"),
    late_percent=("late", "mean"),
)
district_stats["avg_delivery_min"] = district_stats["avg_delivery_min"].round(2)
district_stats["late_percent"] = (district_stats["late_percent"] * 100).round(2)
district_stats = district_stats.sort_values("late_percent", ascending=False)
print("\n   Per district (sorted from worst to best late %):")
print(district_stats)

# c. top customers and rush hour vs normal
top5 = df.groupby("customer")["price_egp"].sum().sort_values(ascending=False).head(5)
print("\nc. Top 5 customers by total spending (EGP):")
print(top5)

late_rush = df.groupby("rush_hour")["late"].mean() * 100
print("\n   Late orders during rush hour : %.2f %%" % late_rush[1])
print("   Late orders during normal hours: %.2f %%" % late_rush[0])

# ---------------- B3. Dashboard ----------------
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("AlexEats - Weekly Business Dashboard", fontsize=16)

# a. bar chart: revenue per day
ax = axes[0, 0]
ax.bar(revenue_day.index, revenue_day.values, color="steelblue")
ax.set_title("Revenue per Day")
ax.set_xlabel("Day")
ax.set_ylabel("Revenue (EGP)")
ax.tick_params(axis="x", rotation=30)

# b. line chart: orders per hour
ax = axes[0, 1]
ax.plot(orders_hour.index, orders_hour.values, marker="o", color="darkorange")
ax.set_title("Orders per Hour")
ax.set_xlabel("Hour of the day")
ax.set_ylabel("Number of orders")
ax.grid(True)

# c. horizontal bar chart: late % per district
ax = axes[1, 0]
sorted_d = district_stats.sort_values("late_percent")
ax.barh(sorted_d.index, sorted_d["late_percent"], color="indianred")
ax.set_title("Late Orders per District")
ax.set_xlabel("Late orders (%)")
ax.set_ylabel("District")

# d. scatter: distance vs delivery minutes
ax = axes[1, 1]
normal = df[df["rush_hour"] == 0]
rush = df[df["rush_hour"] == 1]
ax.scatter(normal["distance_km"], normal["delivery_minutes"], color="green", alpha=0.6, label="normal hours")
ax.scatter(rush["distance_km"], rush["delivery_minutes"], color="red", alpha=0.6, label="rush hour")
ax.axhline(40, color="black", linestyle="--", label="40-minute promise")
ax.set_title("Distance vs Delivery Time")
ax.set_xlabel("Distance (km)")
ax.set_ylabel("Delivery time (minutes)")
ax.legend()
ax.grid(True)

plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig("dashboard.png", dpi=120)
print("\nB3. Dashboard saved as dashboard.png")
plt.show()
