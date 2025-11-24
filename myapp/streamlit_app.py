import streamlit as st
import mysql.connector
import pandas as pd

# Load MySQL credentials from .streamlit/secrets.toml
host = st.secrets["mysql"]["host"]
user = st.secrets["mysql"]["username"]
password = st.secrets["mysql"]["password"]
database = st.secrets["mysql"]["database"]

# Initialize the MySQL connection
try:
    conn = mysql.connector.connect(
        host=host,
        user=user,
        password=password,
        database=database
    )

    # Read from the weather_data table
    df = pd.read_sql('SELECT * FROM weather_data ORDER BY timestamp DESC LIMIT 50', conn)

    # Close the connection
    conn.close()

    # Display the data in Streamlit
    st.title('Säädata Helsingistä')
    st.dataframe(df)

except mysql.connector.Error as err:
    st.error(f"Error: {err}")

