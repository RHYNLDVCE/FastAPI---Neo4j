import os
from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from src.routes import movies, analytics, ui

app = FastAPI(title="Modular Neo4j Graph API")

app.include_router(movies.router)
app.include_router(analytics.router)
app.include_router(ui.router)

# To run: uvicorn main:app --reload