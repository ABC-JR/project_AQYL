from fastapi import APIRouter , Depends , HTTPException


from app.database import Session
from ..  import database

router = APIRouter()





@router.get('/login')
def login(db:Session = Depends(database.get_db)):
    pass




