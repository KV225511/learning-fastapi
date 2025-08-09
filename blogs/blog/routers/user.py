from fastapi import APIRouter,Request,status,HTTPException,Depends
from ..hashing import Hash
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from .. import database,schemas,models

get_db=database.get_db
router=APIRouter(
    prefix="/user",
    tags=["Users"]
)



@router.post('/',response_model=schemas.ShowUser)
def create_user(request:schemas.User,db:Session=Depends(get_db)):
    new_user=models.User(name=request.name,email=request.email,password=Hash.bcrypt(request.password))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get('/{id}',status_code=status.HTTP_302_FOUND,response_model=schemas.ShowUser)
def get_user(id:int,db:Session=Depends(get_db)):
    user=db.query(models.User).filter(models.User.id==id)
    if user:
        return user.first()
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="User not Found")