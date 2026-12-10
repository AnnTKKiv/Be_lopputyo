from fastapi import APIRouter, status, Depends
from sqlmodel import Session

from ..database import control_sencors_crud
from ..database.models import SensorOut, SensorIn
from ..database.database import get_session

router = APIRouter(prefix="/sencors", tags=["check-sencors"])


# Hae kaikki olemassa olevat anturi.
@router.get("", response_model=list[SensorOut])
def get_all_sencors(*, session: Session = Depends(get_session), sector: str = ""):
    return control_sencors_crud.get_all_sencors(session, sector)


# Hae anturi ID:n perusteella.
@router.get("/{sencor_id}", response_model=SensorOut)
def get_sencors_by_id(*, session: Session = Depends(get_session), sencor_id: int):
    return control_sencors_crud.get_sencor_by_id(session, sencor_id)
