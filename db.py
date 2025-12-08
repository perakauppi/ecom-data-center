import os
import pandas as pd
from sqlalchemy import create_engine, text

# Try to import streamlit, but don't fail if it's not available
try:
    import streamlit as st
except ImportError:
    st = None


def get_engine():
    """
    Creates a SQLAlchemy engine.

    Priority:
    1) Streamlit secrets (local app / deployed Streamlit app)
    2) Environment variables (for GitHub Actions, CLI scripts)
    """
    # 1) Streamlit secrets
    if st is not None:
        try:
            cfg = st.secrets["db"]
            user = cfg["user"]
            password = cfg["password"]
            host = cfg["host"]
            port = cfg["port"]
            db_name = cfg["database"]
            url = f"postgresql://{user}:{password}@{host}:{port}/{db_name}"
            return create_engine(url)
        except Exception:
            # fall back to env vars
            pass

    # 2) Environment variables (for GitHub Actions etc.)
    user = os.environ["DB_USER"]
    password = os.environ["DB_PASSWORD"]
    host = os.environ["DB_HOST"]
    port = os.environ.get("DB_PORT", "5432")
    db_name = os.environ["DB_NAME"]

    url = f"postgresql://{user}:{password}@{host}:{port}/{db_name}"
    return create_engine(url)


def get_latest_fx_snapshot():
    engine = get_engine()
    query = """
        select quote_currency, rate
        from fx_rates
        where rate_date = (select max(rate_date) from fx_rates)
        order by quote_currency;
    """
    return pd.read_sql(query, engine)


def get_fx_timeseries(quote_currency: str = "USD"):
    engine = get_engine()
    query = text("""
        select rate_date, rate
        from fx_rates
        where quote_currency = :quote
        order by rate_date;
    """)
    return pd.read_sql(query, engine, params={"quote": quote_currency})


def get_ecb_policy_history():
    engine = get_engine()
    query = """
        select rate_date,
               main_refi_rate,
               deposit_facility_rate,
               marginal_lending_rate
        from ecb_policy_rates
        order by rate_date;
    """
    return pd.read_sql(query, engine)
