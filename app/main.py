from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(title="AI DevOps Agent")

app.include_router(router)
