from fastapi import FastAPI
from core.database import engine, Base
from models import product
from routers import auth, products
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(products.router)

Base.metadata.create_all(bind=engine)
