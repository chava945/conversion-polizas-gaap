from pydantic import BaseModel
from typing import List
from datetime import datetime
from enum import Enum


class JobResponseId(BaseModel):
    id: int
    tipo: str
    detalle: str


class DetailsJob(BaseModel):
    id: int
    tipo: str
    detalle: str
    payload: dict
    fechaCreacion: datetime
    fechaProcesado: datetime


class Document(BaseModel):
    # por definir
    codConcept: str
    fechaDocumento: datetime
    proveedor: str
    serie: str
    folio: str
    fechaVencimiento: datetime
    moneda: str
    tipoCambio: float
    fechaRecepcion: datetime | None = None
    referencia: str | None = None
    observaciones: str | None = None
    uuid: List[str] | None = None
    productos: List[str]


class CreateJob(BaseModel):
    tipo: str
    payload: Document


class ResponseCreateJob(BaseModel):
    id: int
    tipo: str
    payload: dict
