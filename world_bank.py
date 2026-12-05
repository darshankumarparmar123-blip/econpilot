
import csv
import json
from urllib.request import urlopen
from urllib.error import URLError

# World Bank economic indicator codes
INDICATORS = {
    "gdp": "NY.GDP.MKTP.KD.ZG",
    "inflation": "FP.CPI.TOTL.ZG",
    "unemployment": "SL.UEM.TOTL.ZS",
}


def fetch_data(country, indicator):
    code = INDICATORS[indicator]

    url = (
        f"https://api.worldbank.org/v2/country/{country}/indicator/{code}"
        "?format=json&date=2000:2024&per_page=100"
    )

    with urlopen(url, timeout=30) as response:
        result = json.load(response)

    if len(result) < 2 or not isinstance(result[1], list):
        raise ValueError("No data returned. Check the country and indicator.")

    # Remove missing observations
    rows = []

    for item in result[1]:
        if item["value"] is not None:
            rows.append({
                "country": item["country"]["value"],
                "year": int(item["date"]),
                "indicator": item["indicator"]["value"],
                "value": item["value"],
            })

    # Sort observations by year
    return sorted(rows, key=lambda row: row["year"])


def save_csv(rows, filename):
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["country", "year", "indicator", "value"]
        )
        writer.writeheader()
        writer.writerows(rows)


# Run EconPilot data collection engine
if __name__ == "__main__":
    country = "PAK"
    indicator = "gdp"

    try:
        rows = fetch_data(country, indicator)

        if rows:
            filename = f"{country}_{indicator}.csv"
            save_csv(rows, filename)

            print(f"Success: {len(rows)} observations saved to {filename}")
        else:
            print("No non-missing observations found.")

    except (URLError, TimeoutError, ValueError) as error:
        print(f"Unable to retrieve data: {error}")
