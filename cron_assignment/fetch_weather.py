#!/usr/bin/env python3

from datetime import datetime
import toml
import os
import requests
import mysql.connector

# Get the directory of the current script
script_dir = os.path.dirname(os.path.abspath(__file__))
secrets_path = os.path.join(script_dir, "secrets.toml")

# Load secrets from the absolute path
config = toml.load(secrets_path) 

API_KEY = config['api']['api_key']
CITY = config['weather']['city']
URL = f'https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric'

try:
    conn = mysql.connector.connect(
        host=config['database']['host'],
        user=config['database']['user'],
        password=config['database']['password'],
        database=config['database']['name']
    )
    cursor = conn.cursor()

    cursor.execute('''CREATE TABLE IF NOT EXISTS weather_data (id INT AUTO_INCREMENT PRIMARY KEY, city VARCHAR(50), temperature FLOAT, description VARCHAR(100), timestamp DATETIME)''')

    # Fetch weather data
    response = requests.get(URL)
    data = response.json()

    temp = data['main']['temp']
    desc = data['weather'][0]['description']
    timestamp = datetime.now()

    cursor.execute('INSERT INTO weather_data (city, temperature, description, timestamp) VALUES (%s, %s, %s, %s)', (CITY, temp, desc, timestamp))
    conn.commit()

except mysql.connector.Error as err:
    print(f"Database error: {err}")  # Print or handle the error as needed
except Exception as e:
    print(f"An error occurred: {e}")  # Handle other potential exceptions

finally:
    if 'conn' in locals():  # Check if conn was initialized
        cursor.close()
        conn.close()

