from fastapi import APIRouter, Depends
from sqlmodel import Session

from ..database import data_sensors_crud
from ..database.models import SensorOut, MeasurementOut, StatusEventOut
from ..database.database import get_session

router = APIRouter(prefix="/sensors", tags=["check-sensors-data"])


# Hae kaikki olemassa olevat anturit.
@router.get("", response_model=list[SensorOut])
def get_all_sensors(*, session: Session = Depends(get_session)):
    return data_sensors_crud.get_all_sensors(session)


# Hae anturi ID:n perusteella.
@router.get("/{sensor_id}", response_model=SensorOut)
def get_sensors_by_id(*, session: Session = Depends(get_session), sensor_id: int):
    return data_sensors_crud.get_sensor_by_id(session, sensor_id)


# Hae anturin mittaukset.
@router.get("/{sensor_id}/measurements", response_model=list[MeasurementOut])
def get_sensor_measurements(*, session: Session = Depends(get_session), sensor_id: int):
    return data_sensors_crud.get_sensor_measurements(session, sensor_id)


# Hae anturin mittaukset.
@router.get("/{sensor_id}/measurements", response_model=list[MeasurementOut])
def get_sensor_measurements(*, session: Session = Depends(get_session), sensor_id: int):
    return data_sensors_crud.get_sensor_measurements(session, sensor_id)


# Hae anturin tilahistoria.
@router.get("/{sensor_id}/status-history", response_model=list[StatusEventOut])
def get_sensor_status_history(*, session: Session = Depends(get_session), sensor_id: int):
    return data_sensors_crud.get_sensor_status_history(session, sensor_id)


# Hae virhetilanteiden aikaleimat (kaikki tai tietyn anturin).
@router.get("/errors/timestamps", response_model=list[StatusEventOut])
def get_error_timestamps(
    *,
    session: Session = Depends(get_session),
    sensor_id: int | None = None,
):
    return data_sensors_crud.get_error_timestamps(session, sensor_id)
