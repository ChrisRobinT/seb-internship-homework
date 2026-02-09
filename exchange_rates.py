"""ECB Exchange Rates ETL Pipeline"""

import io
import requests
import pandas as pd
import zipfile

# Config
DAILY_URL = "https://www.ecb.europa.eu/stats/eurofxref/eurofxref.zip"
HISTORICAL_URL = "https://www.ecb.europa.eu/stats/eurofxref/eurofxref-hist.zip"
CURRENCIES = ["SEK", "USD", "GBP", "JPY"]
OUTPUT_FILE = "exchange_rates.md"

def extract_rates(url: str) -> pd.DataFrame:
    """Download and extract exchange rates from ECB ZIP file"""
    response = requests.get(url, timeout=10)
    response.raise_for_status()             # Error checking

    with zipfile.ZipFile(io.BytesIO(response.content)) as zip_file:
        csv_name = zip_file.namelist()[0]
        df = pd.read_csv(zip_file.open(csv_name))
        df.columns = df.columns.str.strip()  # Remove leading/trailing spaces
        return df

def main() -> None:
    """Execute the ETL pipeline for exchange rates"""

    # Extract
    daily_rates = extract_rates(DAILY_URL)
    historical_rates = extract_rates(HISTORICAL_URL)

    # Transform
    results = pd.DataFrame({
        'Currency Code': CURRENCIES,
        'Rate': [daily_rates[curr].iloc[0] for curr in CURRENCIES],
        'Mean Historical Rate': [historical_rates[curr].dropna().mean() for curr in CURRENCIES]
    })

    # Load
    with open(OUTPUT_FILE, 'w') as file:
        file.write("# ECB Exchange Rates\n\n")
        file.write(results.to_markdown(index=False, floatfmt=".4f"))

    print(f"Results saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    main()