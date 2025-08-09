# from fastapi import FastAPI
# from typing import Optional
# from pydantic import BaseModel
# import uvicorn

# class Blog(BaseModel):
#     title:str
#     body:str
#     published:Optional[bool]
    
    
# app=FastAPI()

# @app.get('/')
# async def index()->dict[str,str]:
#     return {'data':'blog list'}

# # @app.get("/about")
# # async def about()-> str:
# #     return "An exceptional company"

# # @app.get("/about?limit=10&published=true")
# @app.get("/about")
# def index1(limit:int=10,published:bool=True,sort:Optional[str]=None):
#     #only get 10 published blogs
#     # return published
#     if(published):
#         return {'data':f'{limit} published blogs from the database'}
#     else:
#         return {'data':f'{limit} blogs from database'}

# @app.get('/blog/unpublished')
# def unpublished():
#     return {'data':'all unpublished'}
# # if we put the upublished function below the dynamic routing then it will give an error as it reads the code line by line so if we see the path it will match unpublished with the id but unpublished is not a string so it will give an error

# @app.get('/blog/{id}')
# def show(id: int):
#     return {'data':id}


# @app.get('/blog/{id}/comments')
# def show(id: int):
#     return {'data':{id:{'comments':['comment1','comment2']}}}

# @app.post('/blog')
# def create_blog(blog:Blog):
#     return {'data':f'Blog is created with title as {blog.title} and with body as {blog.body}'}

# # if __name__=="__main__":
# #     uvicorn.run(app,host="127.0.0.1",port=9000)

# # the above command is used to change the localhost port so it is used for debugging puposes and one should no change the default port.