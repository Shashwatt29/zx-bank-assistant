from fastapi import FastAPI
from app.routes.chat import router

app = FastAPI(title="ZX Bank Assistant")

app.include_router(router)
