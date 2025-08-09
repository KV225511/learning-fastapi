from fastapi import APIRouter,Depends,status,HTTPException,Response
from sqlalchemy.orm import Session
from ..schemas import ShowBlog
from .. import schemas,database,models
from typing import List
from ..oauth2 import get_current_user


router=APIRouter(
    prefix="/blog",
    tags=["Blog"]
)
get_db=database.get_db

@router.get('',response_model=List[ShowBlog])
def all(db:Session=Depends(get_db),current_user:schemas.User=Depends(get_current_user)):
        blogs=db.query(models.Blog).all()
        return blogs
    
    
@router.post('',status_code=status.HTTP_201_CREATED)
def create(request:schemas.Blog,db:Session=Depends(get_db),current_user:schemas.User=Depends(get_current_user)):
    new_blog=models.Blog(title=request.title,body=request.body,user_id=1)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog

@router.delete('/{id}',status_code=status.HTTP_204_NO_CONTENT)
def destroy(id,db:Session=Depends(get_db),current_user:schemas.User=Depends(get_current_user)):
    db.query(models.Blog).filter(models.Blog.id==id).delete(synchronize_session=False)
    db.commit()
    
    raise HTTPException(status_code=status.HTTP_202_ACCEPTED,detail="blog is deleted")

@router.put('/id',status_code=status.HTTP_202_ACCEPTED)
def update(id,request:schemas.Blog,db:Session=Depends(get_db),current_user:schemas.User=Depends(get_current_user)):
    blog=db.query(models.Blog).filter(models.Blog.id==id)
    if not blog.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Blog not found')
    else:
        blog.update(request)
        db.commit()
        
    return 'updated successfully'

# @app.get('/blog',response_model=List[ShowBlog],tags=["Blogs"])
# def all(db:Session=Depends(get_db)):
#         blogs=db.query(models.Blog).all()
#         return blogs
    
@router.get('/{id}',status_code=200,response_model=ShowBlog)
def show(id:int,response:Response,db:Session=Depends(get_db),current_user:schemas.User=Depends(get_current_user)):
    blog=db.query(models.Blog).filter(models.Blog.id==id).first()
    if not blog:
        # response.status_code=status.HTTP_404_NOT_FOUND
        # return {'detail':f"Blog with the id {id} is not available"}
        
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Blog with the id {id} is not available")
    return blog