from src.storage.alchemy import Places, Vectors, Session
from src.vectors.text2vec import calc_vec
from src.models.pydantic_models import PlaceParams, FilterParams, VectorParams, ListParams, GeoParams
from sqlalchemy import (
    select, text, insert, and_, func, cast,
    delete, desc
    )
from geoalchemy2 import Geography

from pgvector.sqlalchemy import Vector

async def stats_select():
    async with Session() as session:
        result = await session.execute(
            select(
            Places.category,
            func.count(Places.uid), 
            func.avg(Places.price).label('avg_price'),
            func.min(Places.price).label('min_price'),
            func.max(Places.price).label('max_price'),
            func.avg(Places.rate).label('avg_rate'),
        ).group_by(Places.category))
        return result.mappings().all()

async def insert_params(place: PlaceParams):
    vec = await calc_vec(place.description)    
    async with Session() as session:
        await session.execute(
            insert(Places).values(**place.model_dump())
        )
        await session.execute(
            insert(Vectors).values(**{'uid':place.uid, 'vector': vec})
            )
        await session.commit()
        
async def params_selecting(filter: FilterParams):
    async with Session() as session:
        if filter.category == 'any':
            query = select(Places).where(
                and_(
                    Places.price >= filter.price_ge,
                    Places.price <= filter.price_le,
                    Places.rate >= filter.rate_ge,
                    Places.rate <= filter.rate_le
                    )
            )
        else:
            query = select(Places).where(
                and_(
                    Places.price >= filter.price_ge,
                    Places.price <= filter.price_le,
                    Places.rate >= filter.rate_ge,
                    Places.rate <= filter.rate_le,
                    Places.category == filter.category
                    )
            )
        orderby = Places.price if filter.orderby == 'price' else Places.rate
        result = await session.execute(
            query.offset(filter.offset).limit(filter.limit).order_by(
                desc(orderby) if filter.sort == 'desc' else orderby
                )
        )
        return result.mappings().all()

async def vec_search(filter: VectorParams):
    async with Session() as session:
        ndvec = await calc_vec(filter.prompt)
        vec = cast(ndvec.tolist(), Vector)
        if filter.category == 'any':
            query = select(
                Places, func.cosine_distance(Vectors.vector, vec)
                           ) \
                            .join(Vectors, Vectors.uid == Places.uid) \
                            .order_by(func.cosine_distance(Vectors.vector, vec)) \
                            .offset(filter.offset) \
                            .limit(filter.limit) \

        else:
            query = select(
                Places, func.cosine_distance(Vectors.vector, vec)
                           ) \
                            .join(Vectors, Vectors.uid == Places.uid) \
                            .order_by(desc(func.cosine_distance(Vectors.vector, vec))) \
                            .where(Places.category == filter.category) \
                            .offset(filter.offset) \
                            .limit(filter.limit)
        result = await session.execute(
            query
        )
        return result.mappings().all()

async def ping():
    async with Session() as session:
        result = await session.execute(text('SELECT 1 = 1'))
        return result.first()[0]
    
async def select_info(title: str):
    async with Session() as session:
        query = select(Places).where(Places.title == title)
        result = await session.execute(query)  
        return result.mappings().one_or_none()


async def list_places(filter: ListParams):
    async with Session() as session:
        query = select(Places.title, Places.category)
        if filter.category != 'any':
            query = query.where(Places.category == filter.category)
        result = await session.execute(query.offset(filter.offset).limit(filter.limit))
        return result.mappings().all()


async def delete_place(field: str, value: str):
    async with Session() as session:
        query = delete(Places).where(getattr(Places, field) == value)
        await session.execute(query)
        await session.commit()

async def select_nearest(filter: GeoParams):
    async with Session() as session:
        target_point = func.ST_SetSRID(func.ST_MakePoint(filter.lon, filter.lat),4326).cast(Geography)

        place_point = func.ST_SetSRID(
            func.ST_MakePoint(Places.lon, Places.lat),
            4326
        ).cast(Geography)
        

        query = select(Places) \
            .order_by(
                func.ST_Distance(place_point, target_point)
            ) \
            .offset(filter.offset) \
            .limit(filter.limit)
        
        result = await session.execute(query)
        return result.mappings().all()