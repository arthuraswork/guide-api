from src.storage.alchemy import Places, Vectors, Session
from src.vectors.text2vec import calc_vec
from src.models.pydantic_models import PlaceParams, FilterParams
from sqlalchemy import select, text, insert, or_, and_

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
        result = await session.execute(
            query.offset(filter.offset).limit(filter.limit)
        )
        return result.mappings().all()

async def ping():
    async with Session() as session:
        result = await session.execute(text('SELECT 1 = 1'))
        return result.first()[0]
