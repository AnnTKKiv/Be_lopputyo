from sqlmodel import SQLModel, Field
from datetime import datetime, timezone


class SensorBase(SQLModel):
    temperature_c: float


class SensorIn(SensorBase):
    pass


class SensorOut(SensorBase, table=True):
    id: int = Field(default=None, primary_key=True)
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc))


class SectorBase(SQLModel):
    sector: str


class SectorIn(SectorBase):
    pass


class SectorOut(SectorBase, table=True):
    id: int = Field(default=None, primary_key=True)
