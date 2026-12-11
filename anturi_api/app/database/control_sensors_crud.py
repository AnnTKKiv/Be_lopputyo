from fastapi import HTTPException, Response, status
from .models import SensorIn, SensorOut
from sqlmodel import Session, select


# Funktio uuden anturin luontiin, annetaan tiedot: tunniste, lohko, tila.
def create_new_sensor(session: Session, sensor_in: SensorIn):
    sensor = SensorOut.model_validate(sensor_in)
    session.add(sensor)
    session.commit()
    session.refresh(sensor)
    return sensor


def delete_sensor_by_id(session: Session, sensor_id: int):
    sensor = session.get(SensorOut, sensor_id)
    if not sensor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=f"sensor with id {sensor_id} not found.")
    session.delete(sensor)
    session.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
