from fastapi import FastAPI
from app.routes import router

app = FastAPI(title="DDR Generator")

app.include_router(router)