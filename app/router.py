import asyncio
import base64
from concurrent.futures import ThreadPoolExecutor
from loguru import logger
from fastapi import APIRouter, HTTPException, UploadFile
from fastapi.responses import JSONResponse


from app.stt import stt_generator

router = APIRouter(prefix="/api")

stt_executor = ThreadPoolExecutor(max_workers=1)
stt_lock = asyncio.Lock()

@router.post("/audio")
async def generate_message(file: UploadFile):
    try:

        loop = asyncio.get_running_loop()

        async with stt_lock:
            text = await loop.run_in_executor(
                stt_executor, stt_generator.generate_stt, file
            )

        logger.info(f"Успешный ответ пользователю")
        return JSONResponse(content={
            "text": text
        })
    except Exception as e:
        logger.error(f"Произошла ошибка при ответе пользователю: {e}")
        raise HTTPException(status_code=500, detail="Ошибка получения текста")
