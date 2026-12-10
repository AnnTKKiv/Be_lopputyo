from contextlib import asynccontextmanager
from fastapi import FastAPI
from .database.database import create_db

from fastapi.middleware.cors import CORSMiddleware


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("startataan")
    create_db()
    yield
    print("sammutetaan")

app = FastAPI(lifespan=lifespan)

origins = ["http://localhost:5500",
           "http://127.0.0.1:5500",]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_headers=["*"],
    allow_methods=["*"],
)
