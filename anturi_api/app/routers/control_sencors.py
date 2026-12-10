from fastapi import APIRouter, status, Depends
from sqlmodel import Session

from ..database import control_sencors_crud
from ..database.models import SensorOut, SensorIn
from ..database.database import get_session

router = APIRouter(prefix="/sencors", tags=["control-sencors"])


# Lisää uusi anturi.
@router.post("", status_code=status.HTTP_201_CREATED, response_model=SensorOut)
def create_new_sencor(*, session: Session = Depends(get_session), sencor_in: SensorIn):
    return control_sencors_crud.create_new_sencor(session, sencor_in)


# Muuta anturin tilaa.
@router.put
# Muuta lohkoa mihin anturi kuuluu.
@router.put
# Poistetaan anturi.
@router.delete("/{sencor_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_sencor_by_id(*, session: Session = Depends(get_session), sencor_id: int):
    return control_sencors_crud.delete_sencor_by_id(session, sencor_id)
