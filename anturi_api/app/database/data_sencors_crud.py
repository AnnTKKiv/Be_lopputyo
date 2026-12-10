from fastapi import HTTPException, Response, status
from .models import SensorIn, SensorOut
from sqlmodel import Session, select


def get_all_sencors(session: Session, sector: str = ""):
    if sector != "":
        return session.exec(select(SensorOut).where(SensorOut.sector == sector)).all()
    return session.exec(select(SensorOut)).all()


def get_sencor_by_id(session: Session, sencor_id: int):
    sencor = session.get(SensorOut, sencor_id)
    if not sencor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=f"sencor with id {sencor_id} not found.")
    return sencor
