from fastapi import APIRouter, status, Depends
from sqlmodel import Session

from ..database import data_sensors_crud
from ..database.models import SensorOut, SensorIn
from ..database.database import get_session

router = APIRouter(prefix="/sensors", tags=["check-sensors"])


# Hae kaikki olemassa olevat anturi.
@router.get("", response_model=list[SensorOut])
def get_all_sensors(*, session: Session = Depends(get_session), sector: str = ""):
    return data_sensors_crud.get_all_sensors(session, sector)


# Hae anturi ID:n perusteella.
@router.get("/{sensor_id}", response_model=SensorOut)
def get_sensors_by_id(*, session: Session = Depends(get_session), sensor_id: int):
    return data_sensors_crud.get_sensor_by_id(session, sensor_id)
