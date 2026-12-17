from fastapi import FastAPI
from .lifespan import lifespan

__all__ = (
    "app",
)


app = FastAPI(lifespan=lifespan)
