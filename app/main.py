from fastapi import FastAPI

from app.routes import router

app = FastAPI(
    title="SHL AI Assessment Recommender"
)

app.include_router(router)