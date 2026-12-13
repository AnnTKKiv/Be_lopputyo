from fastapi import APIRouter, status, Depends
from sqlmodel import Session

from ..database import control_sensors_crud
from ..database.models import SensorOut, SensorIn
from ..database.database import get_session

router = APIRouter(prefix="/sensors", tags=["control-sensors"])


# Lisää uusi anturi.
@router.post("", status_code=status.HTTP_201_CREATED, response_model=SensorOut)
def create_new_sensor(*, session: Session = Depends(get_session), sensor_in: SensorIn):
    return control_sensors_crud.create_new_sensor(session, sensor_in)


# # Muuta anturin tilaa.
# @router.put
# # Muuta lohkoa mihin anturi kuuluu.
# @router.put
# Poistetaan anturi.
@router.delete("/{sensor_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_sensor_by_id(*, session: Session = Depends(get_session), sensor_id: int):
    return control_sensors_crud.delete_sensor_by_id(session, sensor_id)
