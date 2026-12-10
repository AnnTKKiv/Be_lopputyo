1. Aja ensin UV

Windows:

powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

Mac tai Linux:

curl -LsSf https://astral.sh/uv/install.sh | sh

2. Luo virtuaaliympäristö

uv venv

3. Aja komento virtuaaliympäristön käynnistämiseksi:

source .venv/bin/activate  # For Linux/Mac

.venv\Scripts\activate     # For Windows

4. Lataa tarvittavat kirjastot:

uv sync

5. Käynnistä ohjelma: 

fastapi dev app/main.py




#Omat lisäykset
uv init
uv add requests
..\.venv\Scripts\activate