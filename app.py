import streamlit as st
from db import get_latest_fx_snapshot, get_fx_timeseries, get_ecb_policy_history


st.set_page_config(
    page_title="EUR & ECB Intelligence Dashboard",
    page_icon="💶",
    layout="wide",
)

st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Go to",
    ["Home", "FX & ECB Dashboard", "AI FX Analyst (coming soon)"]
)


# Home page
if page == "Home":
    st.title("💶 EUR & ECB Intelligence Dashboard")
    st.subheader("Monitoring EUR FX rates and ECB monetary policy")

    st.markdown(
        """
        This project tracks **EUR foreign exchange rates** and **ECB policy rates**.

        It will include:
        - A cloud **PostgreSQL (Supabase)** database with historical FX and ECB data  
        - An interactive **dashboard** for EUR vs major currencies & policy rates  
        - A simple **AI FX Analyst** that can summarise recent movements  

        Use the menu on the left to navigate.
        """
    )
elif page == "FX & ECB Dashboard":
    st.title("📈 EUR FX & ECB Overview")

    try:
        fx_latest = get_latest_fx_snapshot()
        ecb_hist = get_ecb_policy_history()

        # Top KPIs
        st.subheader("Latest EUR FX snapshot")
        col1, col2, col3 = st.columns(3)

        # Example: pull a few key pairs if they exist
        def get_rate(pairs, cc):
            row = pairs[fx_latest["quote_currency"] == cc]
            if len(row) == 0:
                return None
            return float(row["rate"].iloc[0])

        eur_usd = get_rate(fx_latest, "USD")
        eur_gbp = get_rate(fx_latest, "GBP")
        eur_jpy = get_rate(fx_latest, "JPY")

        if eur_usd:
            col1.metric("EUR/USD", f"{eur_usd:.4f}")
        if eur_gbp:
            col2.metric("EUR/GBP", f"{eur_gbp:.4f}")
        if eur_jpy:
            col3.metric("EUR/JPY", f"{eur_jpy:.2f}")

        # Time series chart for a selected pair
        st.subheader("EUR vs selected currency over time")
        quote = st.selectbox("Select quote currency", ["USD", "GBP", "CHF", "JPY"])
        ts = get_fx_timeseries(quote)
        if not ts.empty:
            st.line_chart(ts, x="rate_date", y="rate")

        # ECB policy rates chart (if any data)
        if not ecb_hist.empty:
            st.subheader("ECB policy rates over time")
            st.line_chart(
                ecb_hist.set_index("rate_date")[["main_refi_rate", "deposit_facility_rate", "marginal_lending_rate"]]
            )

    except Exception as e:
        st.error("Could not load FX / ECB data yet. Have you populated the tables?")
        st.exception(e)
