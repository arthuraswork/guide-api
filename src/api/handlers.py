from fastapi import APIRouter, Depends, Query, HTTPException
from fastapi.responses import Response, JSONResponse
from typing import Literal
from src.models.pydantic_models import (
    FilterParams, VectorParams, PlaceParams, ListParams, GeoParams
    )
from src.storage.tools import (
    insert_params, params_selecting,
    vec_search, ping, select_info,
    stats_select, list_places, delete_place,
    select_nearst
    )
router = APIRouter()

@router.get('/filter')
async def filter_func(params = Depends(FilterParams)): 
    rows = await params_selecting(params)
    return rows

@router.get('/info')
async def filter_func(title: str = Query()): 
    row = await select_info(title) 
    if not row:
        raise HTTPException(404, "Place not found")
    return row

@router.get('/ping')
async def ping_func():
    response = await ping()
    if response == True:
        return Response('pong')
    raise HTTPException('API in not available',status_code=400)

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
    print(123)
    await insert_params(params)
    print(321)
    return JSONResponse({'message':f'{params.title} inserted'})


@router.get('/list')
async def list_func(params: ListParams = Depends(ListParams)):
    rows = await list_places(params)
    return rows

@router.delete('/delete/')
async def del_func(field: Literal['uid','title'], value: str):
    await delete_place(field, value)
    return JSONResponse({'message':f'{value} deleted'})

@router.get('/nearst')
async def nearst_func(geoparams: GeoParams = Depends(GeoParams)):
    rows = await select_nearst(geoparams)
    return rows