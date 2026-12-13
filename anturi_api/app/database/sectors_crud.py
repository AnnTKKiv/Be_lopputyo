from fastapi import HTTPException, status
from sqlmodel import Session, select
from .models import SectorOut


# Funktio, joka listaa kaikki lohkot.
def get_all_sectors(session: Session):
    return session.exec(select(SectorOut)).all()


# Funktio, jolla luodaan uusi lohko.
def create_sector(session: Session, sector: str):
    clean_sector = sector.strip()
    if not clean_sector:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="sector must not be empty.",
        )

    new_sector = SectorOut(sector=clean_sector)
    session.add(new_sector)
    session.commit()
    session.refresh(new_sector)
    return new_sector
