from fastapi import APIRouter, HTTPException, status, Depends
from ..schemas.jobs import *
from ..models.jobs import Job
from ..database import DB_DEPENDENCY
import json

# from ..auth.security import get_current_client

router = APIRouter(prefix="/Jobs", tags=["Job"])


@router.get(
    "/getJobId/{jobId}", status_code=status.HTTP_200_OK, response_model=JobResponseId
)
async def getJobId(jobId: int, db: DB_DEPENDENCY):
    job = db.query(Job).get(jobId)
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Job no encotrado"
        )
    return {"id": job.id, "tipo": job.tipo, "detalle": job.error or ""}


@router.get(
    "/getDetailJobId/{jobId}", status_code=status.HTTP_200_OK, response_model=DetailsJob
)
async def getDetailJobId(jobId: int, db: DB_DEPENDENCY):
    job = db.query(Job).get(jobId)
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="No se encontro el Job"
        )
    return {
        "id": job.id,
        "tipo": job.tipo,
        "detalle": job.error or "",
        "fechaCreacion": job.fechaCreacion,
        "fechaProcesado": job.fechaProcesado,
        "payload": json.loads(job.payload),  # convierte string → dict
    }


@router.post(
    "/setPurchase", status_code=status.HTTP_200_OK, response_model=ResponseCreateJob
)
async def setPurchase(
    data: CreateJob,
    db: DB_DEPENDENCY,
):
    newJob = Job(
        tipo=data.tipo,
        estado="pendiente",
        payload=data.payload.model_dump_json(),
        intentos=0,
    )

    if not newJob:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Error al generar el Job"
        )

    db.add(newJob)
    db.commit()
    db.refresh(newJob)

    return {
        "id": newJob.id,
        "tipo": newJob.tipo,
        # se convierte de nuevo a json
        "payload": json.loads(newJob.payload),
    }
