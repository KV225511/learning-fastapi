from fastapi import FastAPI
from . import models,database
from fastapi.middleware.cors import CORSMiddleware
from .routes import transactions




models.Base.metadata.create_all(database.engine)
app=FastAPI()

app.include_router(transactions.router)

origins=[
    'http://localhost:5173',
    "http://127.0.0.1:5173",
]


app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*']
)

