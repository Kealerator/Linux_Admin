#!/bin/bash
#
# Polku virtuaali ympäristöön
VENV_DIR="venv"

if [ ! -d "$VENV_DIR" ]; then
	echo "Luodaan virtuaaliympäristö..."
	python3 -m venv $VENV_DIR
fi

# Aktivoi virtuaaliympäristö
source $VENV_DIR/bin/activate


# Asenna riippuvuudet requirements.txt -tiedostosta
if [ -f "requirements.txt" ]; then
	echo "Asennetaan riippuvuudet..."
	pip install --upgrade pip
	pip install -r requirements.txt
else
	echo "requirements.txt ei löytynyt!"
fi

# Suorita fetch_weather.py
if [ -f "fetch_weather.py" ]; then
	echo "Suoritetaan fetch_weather.py..."
	python3 fetch_weather.py
else
	echo "fetch_weather.py ei löytynyt!"
fi

echo "Valmis!"
