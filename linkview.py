import streamlit as st
from supabase import create_client, Client

# Initialize connection (cached so it only runs once)
@st.cache_resource
def init_connection() -> Client:
    url = st.secrets["SUPABASE_URL"]
    key = st.secrets["SUPABASE_KEY"]
    return create_client(url, key)

supabase = init_connection()

# Perform query (cached for 10 minutes to reduce database hits)
@st.cache_data(ttl=600)
def run_query():
    return supabase.table("menu_item").select("*").execute()

# Fetch and display data
response = run_query()
rows = response.data

if rows:
    st.header("Welcome to Our Hotel")
    st.dataframe(rows)  # Displays data in an interactive table
else:
    st.write("No data found.")
