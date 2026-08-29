import requests
import csv
import time

# Your 4 funds: (scheme_code, category we're labeling it as)
funds = [
    (120620, "Index Fund"),
    (120586, "Large Cap"),
    (118989, "Mid Cap"),
    (119551, "Debt Fund"),
]

all_rows = []

for scheme_code, category in funds:
    print(f"Fetching data for scheme {scheme_code}...")
    url = f"https://api.mfapi.in/mf/{scheme_code}"

    result = None
    for attempt in range(5):  # try up to 5 times
        try:
            response = requests.get(url, timeout=15)
            result = response.json()
            break  # success, stop retrying
        except Exception as e:
            print(f"  Attempt {attempt + 1} failed, retrying in 3 seconds...")
            time.sleep(3)

    if result is None:
        print(f"  Could not fetch scheme {scheme_code} after several tries. Skipping.")
        continue

    scheme_name = result["meta"]["scheme_name"]
    fund_house = result["meta"]["fund_house"]

    for entry in result["data"]:
        all_rows.append({
            "SchemeCode": scheme_code,
            "SchemeName": scheme_name,
            "FundHouse": fund_house,
            "Category": category,
            "Date": entry["date"],
            "NAV": entry["nav"]
        })

    time.sleep(1)  # small pause between funds, be nice to the free API

# Write everything into one CSV file
with open("mutual_fund_data.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["SchemeCode", "SchemeName", "FundHouse", "Category", "Date", "NAV"])
    writer.writeheader()
    writer.writerows(all_rows)

print("Done! Check the folder for mutual_fund_data.csv")