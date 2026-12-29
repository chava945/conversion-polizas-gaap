from fastapi import APIRouter, Depends, HTTPException, status, Response
from sqlalchemy.exc import IntegrityError
from sqlalchemy import select
from ..models.cuenta_mapeo import CuentaMapeo
from ..models.catalogos import *
from ..database import DB_DEPENDENCY
from ..schemas.cuenta_mapeo import setCuentaMapeo, ResponseCuentas

router = APIRouter(
    prefix="/CuentaMapeo",
    tags=["Cuenta mapeo"],
)


@router.post("/setCuentaMapeo/")
def set_cuenta_mapeo(
    data: setCuentaMapeo,
    db: DB_DEPENDENCY,
):
    if not data.cuenta_mx or not data.cuenta_mx.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Falta la cuenta",
        )

    if not data.descripcion_mx or not data.descripcion_mx.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Falta la descripción",
        )

    # Usa `is None` si ajuste_requerido puede ser False o 0 válidamente.
    if data.ajuste_requerido is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Falta el ajuste",
        )

    cuenta = CuentaMapeo(**data.model_dump())

    try:
        db.add(cuenta)
        db.commit()
        db.refresh(cuenta)
        return cuenta
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="La cuenta ya existe o un catálogo no es válido",
        )
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="No se pudo guardar el mapeo de cuenta",
        )


@router.get("/getCuentas/", response_model=list[ResponseCuentas])
def getCuentas(db: DB_DEPENDENCY):
    stmt = (
        select(
            CuentaMapeo.id,
            CuentaMapeo.cuenta_mx,
            CuentaMapeo.descripcion_mx,
            CatNivelJerarquico.descripcion.label("nivel_jerarquico"),
            CatEstadoFinanciero.descripcion.label("estado_financiero"),
            CatNaturaleza.descripcion.label("naturaleza"),
            CatTipoCuenta.descripcion.label("tipo_cuenta"),
            CatMoneda.descripcion.label("moneda"),
            CuentaMapeo.centro_costo,
            CuentaMapeo.codigo_agrupador_sat,
            CuentaMapeo.cuenta_corporativa,
            CuentaMapeo.descripcion_corporativa,
            CuentaMapeo.clasificacion_corporativo,
            CatTipoMapping.descripcion.label("tipo_mapping"),
            CatReglaMapping.descripcion.label("regla_mapping"),
            CuentaMapeo.gaap_corporativo,
            CuentaMapeo.codigo_diferencia,
            CuentaMapeo.ajuste_requerido,
            CuentaMapeo.cuenta_ajuste,
            CuentaMapeo.regla_fx,
            CuentaMapeo.creado_en,
        )
        .select_from(CuentaMapeo)
        .outerjoin(
            CatNivelJerarquico, CatNivelJerarquico.id == CuentaMapeo.nivel_jerarquico_id
        )
        .outerjoin(
            CatEstadoFinanciero,
            CatEstadoFinanciero.id == CuentaMapeo.estado_financiero_id,
        )
        .outerjoin(CatNaturaleza, CatNaturaleza.id == CuentaMapeo.naturaleza_id)
        .outerjoin(CatTipoCuenta, CatTipoCuenta.id == CuentaMapeo.tipo_cuenta_id)
        .outerjoin(CatMoneda, CatMoneda.id == CuentaMapeo.moneda_id)
        .outerjoin(CatTipoMapping, CatTipoMapping.id == CuentaMapeo.tipo_mapping_id)
        .outerjoin(CatReglaMapping, CatReglaMapping.id == CuentaMapeo.regla_mapping_id)
        .order_by(CuentaMapeo.cuenta_mx)
    )

    filas = db.execute(stmt).mappings().all()
    return filas


@router.get("/getCuenta/{id}", response_model=ResponseCuentas)
def getCuentasId(id: int, db: DB_DEPENDENCY):
    stmt = (
        select(
            CuentaMapeo.id,
            CuentaMapeo.cuenta_mx,
            CuentaMapeo.descripcion_mx,
            CatNivelJerarquico.descripcion.label("nivel_jerarquico"),
            CatEstadoFinanciero.descripcion.label("estado_financiero"),
            CatNaturaleza.descripcion.label("naturaleza"),
            CatTipoCuenta.descripcion.label("tipo_cuenta"),
            CatMoneda.descripcion.label("moneda"),
            CuentaMapeo.centro_costo,
            CuentaMapeo.codigo_agrupador_sat,
            CuentaMapeo.cuenta_corporativa,
            CuentaMapeo.descripcion_corporativa,
            CuentaMapeo.clasificacion_corporativo,
            CatTipoMapping.descripcion.label("tipo_mapping"),
            CatReglaMapping.descripcion.label("regla_mapping"),
            CuentaMapeo.gaap_corporativo,
            CuentaMapeo.codigo_diferencia,
            CuentaMapeo.ajuste_requerido,
            CuentaMapeo.cuenta_ajuste,
            CuentaMapeo.regla_fx,
            CuentaMapeo.creado_en,
        )
        .select_from(CuentaMapeo)
        .outerjoin(
            CatNivelJerarquico, CatNivelJerarquico.id == CuentaMapeo.nivel_jerarquico_id
        )
        .outerjoin(
            CatEstadoFinanciero,
            CatEstadoFinanciero.id == CuentaMapeo.estado_financiero_id,
        )
        .outerjoin(CatNaturaleza, CatNaturaleza.id == CuentaMapeo.naturaleza_id)
        .outerjoin(CatTipoCuenta, CatTipoCuenta.id == CuentaMapeo.tipo_cuenta_id)
        .outerjoin(CatMoneda, CatMoneda.id == CuentaMapeo.moneda_id)
        .outerjoin(CatTipoMapping, CatTipoMapping.id == CuentaMapeo.tipo_mapping_id)
        .outerjoin(CatReglaMapping, CatReglaMapping.id == CuentaMapeo.regla_mapping_id)
        .where(CuentaMapeo.id == id)
        .order_by(CuentaMapeo.cuenta_mx)
    )
    fila = db.execute(stmt).mappings().first()
    if not fila:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="No se encontro la cuenta"
        )
    return fila


@router.put("/getCuenta/{id}", response_model=setCuentaMapeo)
def putCuentasId(id: int, data: setCuentaMapeo, db: DB_DEPENDENCY):
    cuenta = db.get(CuentaMapeo, id)
    if cuenta is None:
        raise HTTPException(status_code=404, detail="No se encontró la cuenta")
    for campo, valor in data.model_dump().items():
        setattr(cuenta, campo, valor)

    try:
        db.commit()
        db.refresh(cuenta)
        return cuenta
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="...")


@router.delete(
    "/deleteCuenta/{id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_cuenta_id(id: int, db: DB_DEPENDENCY):
    cuenta = db.get(CuentaMapeo, id)

    if cuenta is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No se encontró la cuenta",
        )

    db.delete(cuenta)
    db.commit()

    return Response(status_code=status.HTTP_204_NO_CONTENT)
