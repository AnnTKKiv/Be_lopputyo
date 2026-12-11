from fastapi import HTTPException, Response, status
from .models import SensorIn, SensorOut
from sqlmodel import Session, select


def get_all_sensors(session: Session, sector: str = ""):
    if sector != "":
        return session.exec(select(SensorOut).where(SensorOut.sector == sector)).all()
    return session.exec(select(SensorOut)).all()


def get_sensor_by_id(session: Session, sensor_id: int):
    sensor = session.get(SensorOut, sensor_id)
    if not sensor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=f"sensor with id {sensor_id} not found.")
    return sensor
