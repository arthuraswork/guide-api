from sentence_transformers import SentenceTransformer
from concurrent.futures import ThreadPoolExecutor
from src.utils.consts import MAX_PROC
import numpy
import asyncio

executor = ThreadPoolExecutor(max_workers=MAX_PROC)
model = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')


def encoding(texts: list[str]):
    return model.encode(texts)

async def calc_vec(text: str):
    texts = [text]
    loop = asyncio.get_event_loop()
    vec = await loop.run_in_executor(
        executor,
        encoding,
        texts
        )
    return vec[0]