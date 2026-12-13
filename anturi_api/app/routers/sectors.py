from fastapi import APIRouter, status, Depends
from sqlmodel import Session

from ..database import data_sensors_crud
from ..database.models import SensorOut, SensorIn
from ..database.database import get_session

router = APIRouter(prefix="/sensors", tags=["check-sensors"])

# Lisää uusi lohko

# Poista lohko
# Muokkaa lohkoa (lisää siihen antureita)
# Muokkaa lohkoa (poista antureita)
