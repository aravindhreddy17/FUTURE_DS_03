import pandas as pd
import matplotlib.pyplot as plt
import os

file_path = os.path.join(
    os.path.expanduser("~"),
    "Desktop",
    "FUTURE_DS_03",
    "marketing_funnel_data.csv"
)

df = pd.read_csv(file_path)

print("\nMarketing Funnel Data:")
print(df)

# Conversion rates
print("\nConversion Rates:")

for i in range(len(df)-1):
    current_stage = df.iloc[i]["Stage"]
    next_stage = df.iloc[i+1]["Stage"]

    current_count = df.iloc[i]["Count"]
    next_count = df.iloc[i+1]["Count"]

    rate = (next_count / current_count) * 100

    print(f"{current_stage} -> {next_stage}: {rate:.2f}%")

# Overall conversion
overall = (df.iloc[-1]["Count"] / df.iloc[0]["Count"]) * 100

print(f"\nOverall Conversion Rate: {overall:.2f}%")

# Funnel chart
plt.figure(figsize=(8,5))
plt.bar(df["Stage"], df["Count"])
plt.title("Marketing Funnel Performance")
plt.ylabel("Users")
plt.xticks(rotation=20)
plt.tight_layout()
plt.show()