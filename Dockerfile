# Käytetään Pythonin virallista imagea
FROM python:3.12-slim

# Työhakemisto kontin sisällä
WORKDIR /app

# Kopioidaan Python-koodi konttiin
COPY randomizer.py /app/

# Jos tarvitset riippuvuuksia, esim.
# COPY requirements.txt /app/
# RUN pip install -r requirements.txt

# Suoritetaan Python-ohjelma, kun kontti käynnistyy
CMD ["python", "randomizer.py"]
