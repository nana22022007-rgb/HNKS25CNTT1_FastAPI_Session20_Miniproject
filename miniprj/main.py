from fastapi import FastAPI

from database import Base, engine
import models

from routers.student_router import router
from exception_handler import register_exception_handler

Base.metadata.create_all(bind=engine)

app = FastAPI()

register_exception_handler(app)

app.include_router(router)