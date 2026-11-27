import streamlit as st
import pandas as pd
import sys
import os

# Add root directory to path so we can import app modules directly
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# Load Gemini API key from Streamlit Cloud Secrets if available
if "GOOGLE_API_KEY" in st.secrets:
    os.environ["GOOGLE_API_KEY"] = st.secrets["GOOGLE_API_KEY"]

from app.database import seed_database, get_schema_summary
from app.sql_analyst import NLToSQLAnalyst

st.set_page_config(page_title="NL-to-SQL Data Analyst", layout="wide")
st.title("📊 Natural Language to SQL & Data Analyst Assistant")
st.caption("Ask business questions in plain English — powered by Gemini, SQLAlchemy & Pandas")

@st.cache_resource
def init_analyst():
    seed_database()
    return NLToSQLAnalyst()

analyst = init_analyst()

with st.sidebar:
    st.header("🗄️ Live Database Schema")
    st.code(get_schema_summary(), language="sql")

    st.divider()
    st.header("💡 Sample Business Questions")
    st.markdown("""
    - *What is the total revenue by product category?*
    - *Which region generated the highest total sales?*
    - *List the top 3 customers by total spending.*
    - *Show monthly revenue trend for 2026.*
    """)

question = st.text_input(
    "Ask a question about your enterprise sales database:",
    value="What is the total revenue by product category?"
)

if st.button("Run SQL Analysis", type="primary") and question:
    with st.spinner("Generating SQL, executing read-only query, and analyzing data..."):
        res = analyst.ask(question)

        if res["success"]:
            st.success(f"Query executed cleanly in {res['attempts']} attempt(s)!")

            st.subheader("🧠 Executive Business Insights")
            st.markdown(res["insight"])

            col1, col2 = st.columns(2)
            with col1:
                st.subheader("🔍 Generated SQL Query")
                st.code(res["sql_query"], language="sql")
            with col2:
                st.subheader("📋 Query Results (Pandas)")
                df = res["dataframe"]
                st.dataframe(df, use_container_width=True)

            # Automatically render a chart when there is 1 text/category column and >=1 numeric column
            if not df.empty and len(df.columns) >= 2:
                num_cols = df.select_dtypes(include=["number"]).columns.tolist()
                cat_cols = df.select_dtypes(exclude=["number"]).columns.tolist()
                if num_cols and cat_cols:
                    st.subheader("📈 Visual Breakdown")
                    chart_df = df.set_index(cat_cols[0])[num_cols[0]]
                    st.bar_chart(chart_df)
        else:
            st.error(f"Query Blocked or Failed: {res['error']}")
            if res["sql_query"]:
                st.code(res["sql_query"], language="sql")
