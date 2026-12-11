## 1. AJA ENSIN UV

Windows:

powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

Mac tai Linux:

curl -LsSf https://astral.sh/uv/install.sh | sh

## 2. LUO VIRTUAALIYMPÄRISTÖ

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
