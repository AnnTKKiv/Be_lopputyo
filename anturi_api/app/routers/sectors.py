from fastapi import APIRouter, status, Depends
from sqlmodel import Session

from ..database import data_sencors_crud
from ..database.models import SensorOut, SensorIn
from ..database.database import get_session

router = APIRouter(prefix="/sencors", tags=["check-sencors"])
# Lisää uusi lohko
# Poista lohko
# Muokkaa lohkoa ja lisää siihen antureita
# Poista antureita
