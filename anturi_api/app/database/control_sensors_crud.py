from fastapi import HTTPException, Response, status
from sqlmodel import Session
from .models import SensorIn, SensorOut, StatusEventOut, SectorOut, MeasurementOut


# Funktio joka luo uuden sensorin.
def create_new_sensor(session: Session, sensor_in: SensorIn):
    sector = session.get(SectorOut, sensor_in.sector_id)
    if not sector:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Sector with id {sensor_in.sector_id} not found",
        )

    sensor = SensorOut.model_validate(sensor_in)
    session.add(sensor)
    session.commit()
    session.refresh(sensor)
    return sensor


# Funktio, jolla päivitetään anturin tila "error" tai "normal".
def update_sensor_status(session: Session, sensor_id: int, new_status: str):
    sensor = session.get(SensorOut, sensor_id)
    if not sensor:
        raise HTTPException(status.HTTP_404_NOT_FOUND,
                            detail="Sensor not found")

    clean_status = new_status.strip().lower()
    if clean_status not in {"normal", "error"}:
        raise HTTPException(status.HTTP_400_BAD_REQUEST,
                            detail="Invalid status")

    sensor.status = clean_status
    session.add(StatusEventOut(sensor_id=sensor.id, status=clean_status))
    session.commit()
    session.refresh(sensor)
    return sensor


# Funktio, jolla muutetaan olemassa olevan anturin lohko.
def update_sensor_sector(session: Session, sensor_id: int, sector_id: int | None):
    sensor = session.get(SensorOut, sensor_id)
    if not sensor:
        raise HTTPException(status.HTTP_404_NOT_FOUND,
                            detail="Sensor not found")
    if sector_id is not None and not session.get(SectorOut, sector_id):
        raise HTTPException(status.HTTP_404_NOT_FOUND,
                            detail="Sector not found")

    sensor.sector_id = sector_id
    session.commit()
    session.refresh(sensor)
    return sensor


# Funktio, jolla lisätään lämpötila tietoja.
def add_measurement(session: Session, sensor_id: int, temperature_c: float):
    sensor = session.get(SensorOut, sensor_id)
    if not sensor:
        raise HTTPException(status.HTTP_404_NOT_FOUND,
                            detail="Sensor not found")
    if sensor.status == "error":
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            detail="Cannot add measurement while sensor is in error status",
        )

    measurement = MeasurementOut(
        sensor_id=sensor.id,
        temperature_c=round(temperature_c, 1),
    )
    session.add(measurement)
    session.commit()
    session.refresh(measurement)
    return measurement


# Anturin poisto ID:n kautta.
def delete_sensor_by_id(session: Session, sensor_id: int):
    sensor = session.get(SensorOut, sensor_id)
    if not sensor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"sensor with id {sensor_id} not found.",
        )
    session.delete(sensor)
    session.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)


# Funktio, jolla poistetaan lämpötilamittaus.
def delete_measurement(session: Session, measurement_id: int):
    measurement = session.get(MeasurementOut, measurement_id)
    if not measurement:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"measurement with id {measurement_id} not found.",
        )

    session.delete(measurement)
    session.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
