from sqlmodel import SQLModel, Field
from datetime import datetime, timezone


# Yhteinen pohjamalli sektorille, joka määrittää sector-merkkijonokentän.
class SectorBase(SQLModel):
    sector: str


# Syötemalli uuden sektorin luomiseen, joka perii sector-kentän SectorBase-luokasta.
class SectorIn(SectorBase):
    pass


# Sektoreiden tietokantataulu (table=True), jossa on automaattinen pääavain ID ja peritty sector-kenttä.
class SectorOut(SectorBase, table=True):
    id: int = Field(default=None, primary_key=True)


# Tyhjä yhteinen pohjamalli antureille.
class SensorBase(SQLModel):
    pass


# Syötemalli uuden anturin luomiseen, jossa määritellään liitettävän sektorin sector_id.
class SensorIn(SensorBase):
    sector_id: int


# Antureiden tietokantataulu (table=True), jossa on pääavain ID, oletustila "normal", vierasavain sector_id ja UTC-aikaleima created_at.
class SensorOut(SensorBase, table=True):
    id: int = Field(default=None, primary_key=True)
    status: str = "normal"
    sector_id: int = Field(foreign_key="sectorout.id")
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc))


# Mittausten tietokantataulu (table=True), jossa on pääavain id, vierasavain sensor_id, lämpötila temperature_c ja UTC-aikaleima created_at.
class MeasurementOut(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    sensor_id: int = Field(foreign_key="sensorout.id")
    temperature_c: float
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc))


# Tilamuutoshistorian tietokantataulu (table=True), jossa on pääavain id, vierasavain sensor_id, uusi tila status ja UTC-aikaleima created_at.
class StatusEventOut(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    sensor_id: int = Field(foreign_key="sensorout.id")
    status: str
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc))
