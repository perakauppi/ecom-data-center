import streamlit as st
from sqlalchemy import create_engine
import pandas as pd

def get_engine():
    cfg = st.secrets["db"]
    user = cfg["user"]
    password = cfg["password"]
    host = cfg["host"]
    port = cfg["port"]
    db_name = cfg["database"]

    url = f"postgresql://{user}:{password}@{host}:{port}/{db_name}"
    engine = create_engine(url)
    return engine

def get_order_count():
    engine = get_engine()
    query = "select count(*) as n_orders from orders;"
    return pd.read_sql(query, engine)
