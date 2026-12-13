# Anturi-API

FastAPI- ja SQLModel-pohjainen taustapalvelu lohkojen, antureiden, lämpötilamittausten ja tilamuutoshistorian hallintaan.
Käynnistys suoritetaan kehityspuolella.

## 1. AJA ENSIN UV (jos tämä löytyy siirry kohtaan 4.)

Windows:

powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

Mac tai Linux:

curl -LsSf https://astral.sh/uv/install.sh | sh

## 2. LUO VIRTUAALIYMPÄRISTÖ (jos tämä löytyy siirry kohtaan 4.)

uv venv

## 3. AJA KOMENTO VIRTUAALIYMPÄRISTÖN KÄYNNISTÄMISEKSI 

source .venv/bin/activate  # For Linux/Mac

.venv\Scripts\activate     # For Windows

## 4. LATAA TARVITTAVAT KIRJASTOT

uv sync

## 5. KÄYNNISTÄ TARVITTAVAT PAKETIT
uv run 

## 6. KÄYNNISTÄ OHJELMA

fastapi dev app/main.py
