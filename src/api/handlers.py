from fastapi import APIRouter, Depends, Query
from fastapi.responses import Response, JSONResponse
from src.models.pydantic_models import FilterParams, VectorParams, PlaceParams
from src.storage.tools import (
    insert_params, params_selecting,
    vec_search, ping, select_info,
    stats_select)
router = APIRouter()

@router.get('/filter')
async def filter_func(params = Depends(FilterParams)): 
    rows = await params_selecting(params)
    return rows

@router.get('/info')
async def filter_func(title: str = Query()): 
    row = await select_info(title) 
    return row

@router.get('/ping')
async def ping_func():
    response = await ping()
    if response == True:
        return Response('pong')
    return Response(status_code=400)

@router.get('/semantic')
async def semantic_func(params = Depends(VectorParams)): 
    rows = await vec_search(params)
    return rows

@router.get('/stat')
async def stat_func():
    rows = await stats_select()
    return rows

@router.post('/add/')
async def adding_func(params: PlaceParams):
    await insert_params(params)
    return JSONResponse({'message':f'{params.title} inserted'})


