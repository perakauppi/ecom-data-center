
import streamlit as st
from db import get_order_count


# Basic page settings
st.set_page_config(
    page_title="E-commerce Data Science Center",
    page_icon="📊",
    layout="wide",
)

# Sidebar navigation
st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Go to",
    ["Home", "Dashboard (coming soon)", "Virtual AI Analyst (coming soon)"]
)

# Home page
if page == "Home":
    st.title("📊 E-commerce Data Science Center")
    st.subheader("Imaginary Online Store – Data & Analytics Portal")

    st.markdown(
        """
        Welcome to the **Data Science Center** of our imaginary e-commerce company.

        This app will include:
        - A **cloud PostgreSQL (Supabase)** database with sales data  
        - An interactive **performance dashboard** with key KPIs  
        - A **Virtual AI Analyst** chatbot to answer data questions  

        Use the menu on the left to navigate between sections.
        """
    )

elif page == "Dashboard (coming soon)":
    st.title("📈 Performance Dashboard")

    st.write("This dashboard is connected to your live Supabase PostgreSQL database.")

    try:
        df_orders = get_order_count()
        n_orders = int(df_orders["n_orders"][0])
        st.metric("Total orders in database", n_orders)
    except Exception as e:
        st.error("Could not connect to the database. Check secrets.toml or connection settings.")
        st.exception(e)


elif page == "Virtual AI Analyst (coming soon)":
    st.title("🤖 Virtual AI Analyst (coming soon)")
    st.info("This page will host the AI chatbot that can answer questions about performance.")
