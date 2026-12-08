from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
from app.config import settings
from app.database import Base, engine
from app.routers import auth, leads, activities, dashboard

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(title=settings.app_name, version="1.0.0", lifespan=lifespan)
app.include_router(auth.router)
app.include_router(leads.router)
app.include_router(activities.router)
app.include_router(dashboard.router)
app.mount("/static", StaticFiles(directory="app/static"), name="static")

@app.get("/", include_in_schema=False)
def home():
    return RedirectResponse(url="/static/index.html")

@app.get("/health", tags=["Health"])
def health():
    return {"status": "ok"}
