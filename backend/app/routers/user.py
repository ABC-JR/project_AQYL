from typing import List

from fastapi import APIRouter , Depends , HTTPException , status
from sqlalchemy.orm import Session

from .. import database, schemas , models

from ..schemas import  UserCreate


router = APIRouter(
    prefix="/user",
    tags=["user"]
)





@router.post('/' , response_model=schemas.UserResponse)
def create_user(user:UserCreate  ,db:Session = Depends(database.get_db) ):

    new_user  =  models.User(**user.dict())


    checking_user = db.query(models.User).filter(models.User.email == new_user.email).first()

    if checking_user:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT , detail="Email already registered")


    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

@router.delete('/{id}')
async def delete_user(id: int ,  db:Session = Depends(database.get_db)):

    user_query =  db.query(models.User).filter(models.User.id == id).first()

    if user_query:
        db.delete(user_query)
        db.commit()
        return {'message' :'User deleted successfully'}
    raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="User does not exist")


@router.get('/', response_model=List[schemas.UserResponse])
def allusers(db: Session = Depends(database.get_db)):
    return db.query(models.User).all()











