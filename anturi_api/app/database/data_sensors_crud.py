from fastapi import HTTPException, status
from .models import SensorOut, MeasurementOut, StatusEventOut
from sqlmodel import Session, select


# Funktio, joka näyttää kaikki tallennetut anturit.
def get_all_sensors(session: Session):
    return session.exec(select(SensorOut)).all()


# Funktio, jolla voidaan hakea anturi ID:n perusteella.
def get_sensor_by_id(session: Session, sensor_id: int):
    sensor = session.get(SensorOut, sensor_id)
    if not sensor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=f"sensor with id {sensor_id} not found.")
    return sensor


# Funktio, joka antaa anturin mittaukset ID:n perusteella, rajattuna 10.
def get_sensor_measurements(session: Session, sensor_id: int):
    get_sensor_by_id(session, sensor_id)
    statement = (
        select(MeasurementOut)
        .where(MeasurementOut.sensor_id == sensor_id)
        .limit(10)
    )
    return session.exec(statement).all()


# Funktio, joka antaa anturin tilan historian ID:n perusteella.
def get_sensor_status_history(session: Session, sensor_id: int):
    get_sensor_by_id(session, sensor_id)
    statement = select(StatusEventOut).where(
        StatusEventOut.sensor_id == sensor_id)
    return session.exec(statement).all()


# Funktio, virhetilojen aikaleimat. Haun voi toteuttaa ID:llä tai hakea kaikki.
def get_error_timestamps(session: Session, sensor_id: int | None = None):
    statement = select(StatusEventOut).where(StatusEventOut.status == "error")
    if sensor_id is not None:
        get_sensor_by_id(session, sensor_id)
        statement = statement.where(StatusEventOut.sensor_id == sensor_id)
    return session.exec(statement).all()
