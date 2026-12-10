from fastapi import HTTPException, Response, status
from .models import SensorIn, SensorOut
from sqlmodel import Session, select


# Funktio uuden anturin luontiin, annetaan tiedot: tunniste, lohko, tila.
def create_new_sencor(session: Session, sencor_in: SensorIn):
    sencor = SensorOut.model_validate(sencor_in)
    session.add(sencor)
    session.commit()
    session.refresh(sencor)
    return sencor


def delete_sencor_by_id(session: Session, sencor_id: int):
    sencor = session.get(SensorOut, sencor_id)
    if not sencor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=f"sencor with id {sencor_id} not found.")
    session.delete(sencor)
    session.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
