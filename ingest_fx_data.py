from datetime import date, timedelta
import requests
from sqlalchemy import text
import os

from db import get_engine

print("DEBUG DB_HOST in workflow:", os.environ.get("DB_HOST"))

BASE_URL = "https://api.frankfurter.app"

def fetch_and_store_fx(start: date, end: date):
    """
    Fetches EUR FX rates between start and end (inclusive) and stores in fx_rates table.
    """
    url = f"{BASE_URL}/{start.isoformat()}..{end.isoformat()}?from=EUR"
    resp = requests.get(url)
    resp.raise_for_status()
    data = resp.json()

    engine = get_engine()
    with engine.begin() as conn:
        for day_str, rates in data["rates"].items():
            d = date.fromisoformat(day_str)
            for quote, rate in rates.items():
                conn.execute(
                    text("""
                        insert into fx_rates (rate_date, base_currency, quote_currency, rate)
                        values (:d, 'EUR', :q, :r)
                        on conflict (rate_date, base_currency, quote_currency)
                        do update set rate = excluded.rate;
                    """),
                    {"d": d, "q": quote, "r": float(rate)}
                )

if __name__ == "__main__":
    # example: last 90 days
    end = date.today()
    start = end - timedelta(days=90)
    fetch_and_store_fx(start, end)
    print("✅ FX data loaded.")
