from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import declarative_base
from sqlalchemy.dialects.postgresql import JSONB
from pgvector.sqlalchemy import Vector
from sqlalchemy import Column, Integer, String, REAL, ForeignKey, UUID, DOUBLE_PRECISION
from dotenv import load_dotenv
from src.utils.consts import VECTOR_LEN, AUTHKEY
import os
load_dotenv()

engine = create_async_engine(url= os.getenv(AUTHKEY), echo= True)
Base = declarative_base()
Session = async_sessionmaker(
    engine, 
    class_=AsyncSession,
    expire_on_commit=False
)

class Places(Base):
    __tablename__ = 'places'
    uid = Column(UUID(as_uuid=True), primary_key=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=True)
    category = Column(String, nullable=False, index=True)
    rate = Column(Integer, nullable=True)
    price = Column(Integer, default=0)
    lat = Column(DOUBLE_PRECISION, nullable=True)
    lon = Column(DOUBLE_PRECISION, nullable=True)
    details = Column(JSONB, nullable=True)

class Vectors(Base):
    __tablename__ = 'vectors'
    uid    = Column(UUID(as_uuid=True), ForeignKey('places.uid', ondelete='CASCADE'), primary_key=True) 
    vector = Column(Vector(VECTOR_LEN))

