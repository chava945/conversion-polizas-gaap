from fastapi import FastAPI, HTTPException, status
from sqlalchemy import text
from .database import DB_DEPENDENCY
from .routers import catalogos, cuenta_mapeo, jobs
from fastapi.middleware.cors import CORSMiddleware
from app.config import CORS_ORIGINS

app = FastAPI(
    title="Contpaqi Job Processor API",
    description="API encargada de copiar una empresa a la otra",
    version="1.0.0",
    # root_path="/comercial",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,  # lista de orígenes permitidos
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health(db: DB_DEPENDENCY):
    try:
        db.execute(text("SELECT 1"))
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="No hay conexion con la Base de datos",
        )
    return {"status": "ok"}


app.include_router(jobs.router)
app.include_router(catalogos.router)
app.include_router(cuenta_mapeo.router)
