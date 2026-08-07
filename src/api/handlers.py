from fastapi import APIRouter, Depends, Query
from fastapi.responses import Response
from src.models.pydantic_models import FilterParams, VectorParams, PlaceParams
from src.storage.tools import ping
from src.storage.tools import insert_params, params_selecting
router = APIRouter()

@router.get('/filter')
async def filter_func(params = Depends(FilterParams)): 
    rows = await params_selecting(params)
    []

@router.get('/info')
async def filter_func(title: str = Query()): 
    ...

@router.get('/ping')
async def ping_func():
    response = await ping()
    if response == True:
        return Response('pong')
    return Response(status_code=400)

@router.get('/semantic')
async def semantic_func(params: VectorParams): 
    ...

@router.get('/stat')
async def stat_func(params):
    ...

@router.post('/add/')
async def adding_func(params: PlaceParams):
    print(params.model_dump())
    await insert_params(params)


