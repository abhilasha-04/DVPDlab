import zipfile
import pandas as pd
import matplotlib.pyplot as plt

zip_path = r"C:\Users\abhid\Downloads\archive (3).zip"

with zipfile.ZipFile(zip_path, "r") as z:
    with z.open("testset.csv") as f:
        df = pd.read_csv(f)

df.columns = df.columns.str.strip()

print("Dataset columns:")
print(df.columns.tolist())

weather = df[["datetime_utc", "_tempm"]].copy()

weather.rename(
    columns={
        "datetime_utc": "timestamp",
        "_tempm": "temperature"
    },
    inplace=True
)

weather["timestamp"] = pd.to_datetime(
    weather["timestamp"],
    format="%Y%m%d-%H:%M",
    errors="coerce"
)

weather["temperature"] = pd.to_numeric(
    weather["temperature"],
    errors="coerce"
)

weather = weather.dropna(
    subset=["timestamp", "temperature"]
)


HOT_THRESHOLD = 40
COLD_THRESHOLD = 5

extreme_days = weather[
    (weather["temperature"] >= HOT_THRESHOLD) |
    (weather["temperature"] <= COLD_THRESHOLD)
].copy()

extreme_days["extreme_type"] = extreme_days["temperature"].apply(
    lambda temp:
        "Extremely Hot"
        if temp >= HOT_THRESHOLD
        else "Extremely Cold"
)

print("\nExtreme weather records:")
print(extreme_days.to_string(index=False))

print("\nNumber of extreme records:")
print(len(extreme_days))

print("\nExtreme record counts:")
print(extreme_days["extreme_type"].value_counts())


hot = extreme_days[
    extreme_days["extreme_type"] == "Extremely Hot"
]

cold = extreme_days[
    extreme_days["extreme_type"] == "Extremely Cold"
]


plt.figure(figsize=(14, 6))

plt.plot(
    weather["timestamp"],
    weather["temperature"],
    linewidth=1,
    label="Temperature"
)

plt.scatter(
    hot["timestamp"],
    hot["temperature"],
    s=40,
    label="Extremely Hot (≥ 40°C)"
)
plt.scatter(
    cold["timestamp"],
    cold["temperature"],
    s=40,
    label="Extremely Cold (≤ 5°C)"
)

plt.axhline(
    HOT_THRESHOLD,
    linestyle="--",
    linewidth=1,
    label="Hot threshold (40°C)"
)

plt.axhline(
    COLD_THRESHOLD,
    linestyle="--",
    linewidth=1,
    label="Cold threshold (5°C)"
)

plt.title("Delhi Temperature Trend with Extreme Days")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.show()

output_file = "delhi_extreme_days.csv"

extreme_days.to_csv(
    output_file,
    index=False
)

print("\nExtreme-day list saved as:", output_file)
