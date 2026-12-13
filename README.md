# Anturi-API

FastAPI- ja SQLModel-pohjainen taustapalvelu lohkojen, antureiden, lämpötilamittausten ja tilamuutoshistorian hallintaan.
Käynnistys suoritetaan kehityspuolella.

Aja komennot projektin juurikansiossa, siinä missä `pyproject.toml` sijaitsee eli `Be_lopputyo_main`.

## Tee vaiheet 1–3 vain, jos `uv` tai virtuaaliympäristö puuttuu

## 1. ASENNA UV

Windows:
```powershell
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Mac tai Linux:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## 2. LUO VIRTUAALIYMPÄRISTÖ
```powershell
uv venv
```

## 3. AJA KOMENTO VIRTUAALIYMPÄRISTÖN KÄYNNISTÄMISEKSI
```bash
source .venv/bin/activate     # Linux/Mac
```
```powershell
.venv\Scripts\Activate.ps1    # Windows (PowerShell)
```

## 4. LATAA TARVITTAVAT KIRJASTOT
```powershell
uv sync
```

## 5. KÄYNNISTÄ OHJELMA PÄÄKANSIOSSA
```powershell
uv run fastapi dev anturi_api/app/main.py
```

Avoin API-dokumentaatio löytyy ohjelman käynnistyttyä osoitteesta `[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)`.
