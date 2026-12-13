from fastapi import APIRouter, status, Depends
from sqlmodel import Session

from ..database import control_sensors_crud
from ..database.models import SensorOut, SensorIn, MeasurementOut
from ..database.database import get_session

router = APIRouter(prefix="/sensors", tags=["control-sensors"])


# Lisää uusi anturi.
@router.post("", status_code=status.HTTP_201_CREATED, response_model=SensorOut)
def create_new_sensor(*, session: Session = Depends(get_session), sensor_in: SensorIn):
    return control_sensors_crud.create_new_sensor(session, sensor_in)


# Muuta anturin tilaa.
@router.put("/{sensor_id}/status", response_model=SensorOut)
def update_sensor_status(
    *,
    session: Session = Depends(get_session),
    sensor_id: int,
    new_status: str,
):
    return control_sensors_crud.update_sensor_status(session, sensor_id, new_status)


# Muuta anturin lohkoa.
@router.put("/{sensor_id}/sector", response_model=SensorOut)
def update_sensor_sector(
    *,
    session: Session = Depends(get_session),
    sensor_id: int,
    sector_id: int | None = None,
):
    return control_sensors_crud.update_sensor_sector(session, sensor_id, sector_id)


# Lisää mittaustuloksia.
@router.post(
    "/{sensor_id}/measurements",
    status_code=status.HTTP_201_CREATED,
    response_model=MeasurementOut,
)
def add_measurement(
    *,
    session: Session = Depends(get_session),
    sensor_id: int,
    temperature_c: float,
):
    return control_sensors_crud.add_measurement(session, sensor_id, temperature_c)


# Poistetaan mittauksia.
@router.delete("/measurements/{measurement_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_measurement(*, session: Session = Depends(get_session), measurement_id: int):
    return control_sensors_crud.delete_measurement(session, measurement_id)


# Poistetaan anturi.
@router.delete("/{sensor_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_sensor_by_id(*, session: Session = Depends(get_session), sensor_id: int):
    return control_sensors_crud.delete_sensor_by_id(session, sensor_id)
