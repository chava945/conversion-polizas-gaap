from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from ..models.catalogos import *
from ..schemas.catalogos import CatBase
from ..database import DB_DEPENDENCY

router = APIRouter(
    prefix="/Catalogos",
    tags=["Catalogos"],
)


@router.get("/CatEstadoFinancieroList/", response_model=list[CatBase])
async def catEstadoFinancieroList(db: DB_DEPENDENCY):
    return db.scalars(
        select(CatEstadoFinanciero)
        .where(CatEstadoFinanciero.activo == True)
        .order_by(CatEstadoFinanciero.id)
    ).all()


@router.get("/CatMonedaList/", response_model=list[CatBase])
async def catMonedaList(db: DB_DEPENDENCY):
    return db.scalars(
        select(CatMoneda).where(CatMoneda.activo == True).order_by(CatMoneda.id)
    ).all()


@router.get("/CatNaturalezaList/", response_model=list[CatBase])
async def catNaturalezaList(db: DB_DEPENDENCY):
    return db.scalars(
        select(CatNaturaleza)
        .where(CatNaturaleza.activo == True)
        .order_by(CatNaturaleza.id)
    ).all()


@router.get("/CatNivelJerarquicoList/", response_model=list[CatBase])
async def catNivelJerarquicoList(db: DB_DEPENDENCY):
    return db.scalars(
        select(CatNivelJerarquico)
        .where(CatNivelJerarquico.activo == True)
        .order_by(CatNivelJerarquico.id)
    ).all()


@router.get("/CatReglaMappingList/", response_model=list[CatBase])
async def catReglaMappingList(db: DB_DEPENDENCY):
    return db.scalars(
        select(CatReglaMapping)
        .where(CatReglaMapping.activo == True)
        .order_by(CatReglaMapping.id)
    ).all()


@router.get("/CatTipoCuentaList/", response_model=list[CatBase])
async def catTipoCuentaList(db: DB_DEPENDENCY):
    return db.scalars(
        select(CatTipoCuenta)
        .where(CatTipoCuenta.activo == True)
        .order_by(CatTipoCuenta.id)
    ).all()


@router.get("/CatTipoMappingList/", response_model=list[CatBase])
async def catTipoMappingList(db: DB_DEPENDENCY):
    return db.scalars(
        select(CatTipoMapping)
        .where(CatTipoMapping.activo == True)
        .order_by(CatTipoMapping.id)
    ).all()
