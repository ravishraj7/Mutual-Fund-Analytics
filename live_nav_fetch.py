import requests
import pandas as pd
from pathlib import Path

# Mutual fund scheme codes
schemes = {
    125497: "HDFC Top 100 Direct",
    109551: "SBI Bluechip",
    120503: "ICICI Bluechip",
    118632: "Nippon Large Cap",
    119092: "Axis Bluechip",
    120841: "Kotak Bluechip"
}

all_nav_data = []

for code, name in schemes.items():
    url = f"https://api.mfapi.in/mf/{code}"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        result = response.json()

        df = pd.DataFrame(result["data"])
        df["scheme_code"] = code
        df["scheme_name"] = name

        all_nav_data.append(df)

        print(f"{name}: {len(df)} NAV records fetched")

    except Exception as error:
        print(f"Error fetching {name}: {error}")

# Combine and save the NAV data
if all_nav_data:
    final_df = pd.concat(all_nav_data, ignore_index=True)

    output_path = Path("data/raw/live_nav_data.csv")
    final_df.to_csv(output_path, index=False)

    print("\nNAV data saved successfully!")
    print("Total records:", len(final_df))
else:
    print("No NAV data was fetched.")