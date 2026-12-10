from sqlmodel import SQLModel, Field
from datetime import datetime


class SensorBase(SQLModel):
    model: str
    sector: str


class SensorIn(SensorBase):
    pass


class SensorOut(SensorBase, table=True):
    id: int = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.now)


class SectorBase(SQLModel):
    name: str
    sector: str


class SectorIn(SectorBase):
    pass


class SectorOut(SectorBase, table=True):
    id: int = Field(default=None, primary_key=True)
