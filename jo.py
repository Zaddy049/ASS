#!/usr/bin/env python3

import requests
from pathlib import Path

YEAR = input("Enter year: ")
MONTH = input("Enter month (01-12): ")

download_dir = Path(f"{YEAR}-{MONTH}")
download_dir.mkdir(exist_ok=True)

for day in range(1, 32):
    day_str = f"{day:02d}"

    url = (
        f"https://raw.githubusercontent.com/"
        f"databricks/Spark-The-Definitive-Guide/"
        f"master/data/retail-data/by-day/"
        f"{YEAR}-{MONTH}-{day_str}.csv"
    )

    try:
        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            filename = download_dir / f"{YEAR}-{MONTH}-{day_str}.csv"

            with open(filename, "wb") as file:
                file.write(response.content)

            print(f"Downloaded: {filename}")
        else:
            print(f"Not found: {day_str}")

    except Exception as e:
        print(f"Error downloading {day_str}: {e}")

print("Done!")
