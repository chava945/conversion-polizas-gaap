from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    DateTime,
    ForeignKey,
    text,
    func,
)
from app.database import Base


class CuentaMapeo(Base):
    __tablename__ = "cuenta_mapeo"

    id = Column(Integer, primary_key=True)
    cuenta_mx = Column(String(30), nullable=False, unique=True)
    descripcion_mx = Column(String(200), nullable=False)
    nivel_jerarquico_id = Column(
        Integer, ForeignKey("cat_nivel_jerarquico.id"), nullable=True
    )
    estado_financiero_id = Column(
        Integer, ForeignKey("cat_estado_financiero.id"), nullable=True
    )
    naturaleza_id = Column(Integer, ForeignKey("cat_naturaleza.id"), nullable=True)
    tipo_cuenta_id = Column(Integer, ForeignKey("cat_tipo_cuenta.id"), nullable=True)
    moneda_id = Column(Integer, ForeignKey("cat_moneda.id"), nullable=True)
    centro_costo = Column(String(50), nullable=True)
    codigo_agrupador_sat = Column(String(50), nullable=True)
    cuenta_corporativa = Column(String(50), nullable=True)
    descripcion_corporativa = Column(String(200), nullable=True)
    clasificacion_corporativo = Column(String(200), nullable=True)
    tipo_mapping_id = Column(Integer, ForeignKey("cat_tipo_mapping.id"), nullable=True)
    regla_mapping_id = Column(
        Integer, ForeignKey("cat_regla_mapping.id"), nullable=True
    )
    gaap_corporativo = Column(String(200), nullable=True)
    diferencia_contable = Column(String(500), nullable=True)
    codigo_diferencia = Column(String(50), nullable=True)
    ajuste_requerido = Column(Boolean, nullable=False, server_default=text("0"))
    cuenta_ajuste = Column(String(50), nullable=True)
    regla_fx = Column(String(200), nullable=True)
    creado_en = Column(DateTime, nullable=False, server_default=func.getdate())
    modificado_en = Column(DateTime, nullable=True, onupdate=func.getdate())
