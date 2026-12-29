from typing import Optional
from pydantic import BaseModel
from datetime import datetime


class setCuentaMapeo(BaseModel):
    cuenta_mx: str
    descripcion_mx: str

    nivel_jerarquico_id: Optional[int] = None
    estado_financiero_id: Optional[int] = None
    naturaleza_id: Optional[int] = None
    tipo_cuenta_id: Optional[int] = None
    moneda_id: Optional[int] = None

    centro_costo: Optional[str] = None
    codigo_agrupador_sat: Optional[str] = None
    cuenta_corporativa: Optional[str] = None
    descripcion_corporativa: Optional[str] = None
    clasificacion_corporativo: Optional[str] = None
    tipo_mapping_id: Optional[int] = None
    regla_mapping_id: Optional[int] = None
    gaap_corporativo: Optional[str] = None
    diferencia_contable: Optional[str] = None
    codigo_diferencia: Optional[str] = None

    ajuste_requerido: bool = False
    cuenta_ajuste: Optional[str] = None
    regla_fx: Optional[str] = None


class ResponseCuentas(BaseModel):
    id: int
    cuenta_mx: str
    descripcion_mx: str

    nivel_jerarquico: Optional[str] = None
    estado_financiero: Optional[str] = None
    naturaleza: Optional[str] = None
    tipo_cuenta: Optional[str] = None
    moneda: Optional[str] = None

    centro_costo: Optional[str] = None
    codigo_agrupador_sat: Optional[str] = None
    cuenta_corporativa: Optional[str] = None
    descripcion_corporativa: Optional[str] = None
    clasificacion_corporativo: Optional[str] = None
    tipo_mapping: Optional[str] = None
    regla_mapping: Optional[str] = None
    gaap_corporativo: Optional[str] = None
    diferencia_contable: Optional[str] = None
    codigo_diferencia: Optional[str] = None

    ajuste_requerido: bool = False
    cuenta_ajuste: Optional[str] = None
    regla_fx: Optional[str] = None
    creado_en: datetime
