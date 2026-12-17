from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.src.core.listener.imap import imap_listener

__all__ = (
    "lifespan",
)


@asynccontextmanager
async def lifespan(_: FastAPI):
    await imap_listener.start_listen()
    yield
    await imap_listener.stop_listen()
