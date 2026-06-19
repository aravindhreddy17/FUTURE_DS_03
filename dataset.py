import pandas as pd
import os

folder = os.path.join(os.path.expanduser("~"), "Desktop", "FUTURE_DS_03")

if not os.path.exists(folder):
    os.makedirs(folder)

data = {
    "Stage": [
        "Website Visitors",
        "Leads",
        "Qualified Leads",
        "Opportunities",
        "Customers"
    ],
    "Count": [
        10000,
        2500,
        1200,
        600,
        250
    ]
}

df = pd.DataFrame(data)

file_path = os.path.join(folder, "marketing_funnel_data.csv")
df.to_csv(file_path, index=False)

print("Dataset created!")
print(file_path)