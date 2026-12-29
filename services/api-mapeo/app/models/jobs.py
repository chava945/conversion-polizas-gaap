from sqlalchemy import Column, Integer, String, DateTime, func, Text
from ..database import Base


class Job(Base):
    __tablename__ = "Jobs"

    id = Column(Integer, primary_key=True, index=True)
    tipo = Column(String)
    payload = Column(String)
    estado = Column("Estado", String)

    intentos = Column(Integer, nullable=False, default=0)
    error = Column("Error", Text, nullable=True)
    fechaCreacion = Column(DateTime, server_default=func.getdate())
    fechaProcesado = Column(DateTime, nullable=True)
