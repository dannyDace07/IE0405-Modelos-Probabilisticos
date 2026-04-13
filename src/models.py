from sqlalchemy import create_engine, Column, Integer, String, DateTime, Float
from sqlalchemy.orm import DeclarativeBase, sessionmaker
import os
from dotenv import load_dotenv


class Base(DeclarativeBase):
    pass


load_dotenv()

database_url = os.getenv("DATABASE_URL", "sqlite:///test.db")


class TestData(Base):
    """Tabla para almacenar datos con timestamp y diferencia de tiempo."""

    __tablename__ = "test_data"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(String, nullable=False)  # El "id" de tus datos
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    timestamp = Column(DateTime, nullable=False)
    time_delta = Column(Float, nullable=True)  # Diferencia en segundos respecto al anterior


engine = create_engine(database_url)
Session = sessionmaker(bind=engine)
session = Session()

Base.metadata.create_all(engine)