from sqlalchemy import Column, Integer, String, Boolean, DateTime
from app.database import Base


class CatalogoBase:
    id = Column(Integer, primary_key=True)
    descripcion = Column(String(200), nullable=False)
    activo = Column(Boolean, nullable=False)
    creado_en = Column(DateTime, nullable=False)


class CatEstadoFinanciero(CatalogoBase, Base):
    __tablename__ = "cat_estado_financiero"


class CatMoneda(CatalogoBase, Base):
    __tablename__ = "cat_moneda"


class CatNaturaleza(CatalogoBase, Base):
    __tablename__ = "cat_naturaleza"


class CatNivelJerarquico(CatalogoBase, Base):
    __tablename__ = "cat_nivel_jerarquico"


class CatReglaMapping(CatalogoBase, Base):
    __tablename__ = "cat_regla_mapping"


class CatTipoCuenta(CatalogoBase, Base):
    __tablename__ = "cat_tipo_cuenta"


class CatTipoMapping(CatalogoBase, Base):
    __tablename__ = "cat_tipo_mapping"
