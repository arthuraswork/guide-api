from pydantic import BaseModel, Field, field_validator
from uuid import uuid4, UUID
from typing import Literal

class FilterParams(BaseModel):
    category: str = 'any'
    limit:    int = 10
    offset:   int = 0
    price_ge: int = 0
    price_le: int = 1000
    rate_ge:  int = 0
    rate_le:  int = 5
    orderby: Literal['price', 'rate'] = 'price'
    sort: Literal['asc', 'desc'] = 'asc' 

class VectorParams(BaseModel):
    prompt: str
    category: str = 'any'
    limit: int    = 5
    offset: int   = 0
    orderby: Literal['price', 'rate'] = 'price'
    sort: Literal['asc', 'desc'] = 'asc'
    
class PlaceParams(BaseModel):
    uid: UUID = Field(default_factory=uuid4)
    title: str
    description: str
    category: str
    rate: int
    price: int
    lat: float
    lon: float
    details: dict

    @field_validator('title', 'description', mode='before')
    @classmethod
    def strip_str(cls, v):
        if isinstance(v, str):
            return v.strip()
        return v

class ListParams(BaseModel):
    category: str = 'any'
    offset: int = 0
    limit: int = 10

class DeleteParams(BaseModel):
    field: Literal['uid','title']
    value: str

class GeoParams(BaseModel):
    lat: float
    lon: float
    offset: int = 0
    limit: int = 5
