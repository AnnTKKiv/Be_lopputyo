# Anturi-API

FastAPI- ja SQLModel-pohjainen taustapalvelu lohkojen, antureiden, lämpötilamittausten ja tilamuutoshistorian hallintaan.
Käynnistys suoritetaan kehityspuolella.

Aja komennot projektin juurikansiossa, siinä missä `pyproject.toml` sijaitsee eli `Be_lopputyo_main`.

## Tee vaihe 1 vain jos `uv` puuttuu

## 1. ASENNA UV

Windows:
```powershell
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Mac tai Linux:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## 2. LATAA TARVITTAVAT KIRJASTOT 
```powershell
uv sync
```

## 3. KÄYNNISTÄ OHJELMA PÄÄKANSIOSSA
```powershell
uv run fastapi dev anturi_api/app/main.py
```
## Tai vaihtoehtoisesti `anturi_api` kansion sisällä:
```powershell
uv run fastapi dev app/main.py
```

Avoin API-dokumentaatio löytyy ohjelman käynnistyttyä osoitteesta `(http://127.0.0.1:8000/docs)`.

## HUOM!
### Testauksessa täytyy luoda ensin edes yksi lohko (sector) ennenkuin antureita saa lisättyä projektiin, sillä anturille tulee merkitä lohko, johon se kuuluu. 
