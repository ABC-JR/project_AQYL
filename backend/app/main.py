from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from . import models
from .database import engine
from .routers import auth , user


app =  FastAPI()


models.Base.metadata.create_all(bind=engine)

app.include_router(
    auth.router

)

app.include_router(
    user.router
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
)



