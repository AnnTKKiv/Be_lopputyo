from sqlmodel import SQLModel, Field


class SensorBase(SQLModel):
    model: str
    sector: str


class SensorIn(SensorBase):
    pass


class SensorOut(SensorBase, table=True):
    id: int = Field(default=None, primary_key=True)


class SectorBase(SQLModel):
    name: str
    sector: str


class SectorOut(SectorBase, table=True):
    id: int = Field(default=None, primary_key=True)
