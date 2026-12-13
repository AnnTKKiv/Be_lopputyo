from fastapi import APIRouter, Depends, status
from sqlmodel import Session

from ..database import sectors_crud
from ..database.database import get_session
from ..database.models import SectorOut

router = APIRouter(prefix="/sectors", tags=["sectors"])


# Haetaan kaikki tallennetut lohkot.
@router.get("", response_model=list[SectorOut])
def get_all_sectors(*, session: Session = Depends(get_session)):
    return sectors_crud.get_all_sectors(session)


# Luodaan uusi lohko.
@router.post("", status_code=status.HTTP_201_CREATED, response_model=SectorOut)
def create_sector(*, session: Session = Depends(get_session), sector: str):
    return sectors_crud.create_sector(session, sector)
