from dotenv import load_dotenv
from os import getenv, environ

load_dotenv()
if getenv("HFOFFLINE") in ("True", "1"):
    environ["TRANSFORMERS_OFFLINE"] = "1" 


from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
from src.api.handlers import router
from src.storage.init import init_db
from src.utils.consts import UNSAFE
from src.exceptions.guide_exceptions import TokensNotFound
import uvicorn

try:
    tokens = set(getenv('TOKENS').split(','))
except:
    raise TokensNotFound('Please add token on your .env (TOKENS="my_token")')

@asynccontextmanager
async def init_func(app: FastAPI):
    await init_db()
    yield

app = FastAPI(lifespan=init_func)
app.include_router(router)


@app.middleware('http')
async def check_token(request: Request, call_next):
    if request.method in UNSAFE:
        token = request.headers.get('X-CSRF-Token')
        if not token or token not in tokens:
            return JSONResponse(
            content={'Invalid X-CSRF token, put correct one on headers'},
            status_code=403)
    return await call_next(request)

if __name__ == '__main__':
    uvicorn.run(app=app,
        host=getenv('HOST'), port=int(getenv('PORT'))
    )
