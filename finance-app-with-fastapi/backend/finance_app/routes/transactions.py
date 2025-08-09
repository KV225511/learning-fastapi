from fastapi import APIRouter,Depends,HTTPException,status
from sqlalchemy.orm import Session
from typing import Annotated,List
from .. import models,database,scehmas


router=APIRouter(
    prefix="/transaction",
    tags=["transaction"]
)

@router.post("/",response_model=scehmas.TransactionModel)
async def create_transaction(transaction:scehmas.TransactionBase,db:Session=Depends(database.get_db)):
    db_transaction=models.Transaction(**transaction.model_dump())
    db.add(db_transaction)
    db.commit()
    db.refresh(db_transaction)
    return db_transaction


@router.get('/transactions_all/',response_model=List[scehmas.TransactionModel])
async def read_trqansactions(db:Session=Depends(database.get_db),skip:int=0,limit:int=100):
    transactions=db.query(models.Transaction).offset(skip).limit(limit).all()
    if not transactions:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Required information is not found")
    return transactions
    