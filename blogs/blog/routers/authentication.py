from fastapi import APIRouter,Depends,HTTPException,status
from fastapi.security import OAuth2PasswordRequestForm
from ..schemas import Login
from sqlalchemy.orm import Session
from .. import database,models
from ..hashing import Hash
from ..token import create_access_token
get_db=database.get_db
router=APIRouter(
    prefix="/login",
    tags=["Login"]
)

@router.post("/")
def login(request:OAuth2PasswordRequestForm=Depends(),db:Session=Depends(get_db)):
    user=db.query(models.User).filter(models.User.email==request.username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Invalid Credentials")
    if not Hash.verify(user.password,request.password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Incorrect password or username")
    access_token=create_access_token({'sub':user.email})
    return {'access_token':access_token,'token_type':'bearer'}