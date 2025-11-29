from fastapi import FastAPI
from fastapi.responses import JSONResponse
import os
import asyncpg
import redis.asyncio as redis
from fastapi import HTTPException

app = FastAPI()

@app.get("/health")
async def health():
    return JSONResponse({"status": "ok"})

@app.get("/")
async def root():
    return {"message": "Hello from FastAPI behind Nginx"}

@app.get("/db")
async def db_check():
    pg_url = os.getenv("DATABASE_URL", "postgresql://postgres:root@postgres:5432/docker-db-yo")
    conn = await asyncpg.connect(pg_url)
    val = await conn.fetchval("SELECT 1;")
    await conn.close()
    return {"pg_ok": val}

@app.get("/cache")
async def cache_check():
    redis_url = os.getenv("REDIS_URL", "redis://redis:6379/0")

    r = None
    try:
        # 1. Используем redis.from_url (как в aioredis v2/redis-py)
        # Он сам разбирает строку URL, нам не нужно делать это вручную.
        r = await redis.from_url(redis_url) 
        
        # 2. Проверяем, что соединение установлено (хотя from_url сам бросает исключение при неудаче)
        if not r:
            raise ConnectionError(f"Не удалось подключиться к Redis по адресу {redis_url}")

        await r.set("ping", "pong")
        
        # 3. Декодируем, как и раньше
        v = await r.get("ping")
        return {"redis_ok": v.decode()}
    
    except Exception as e:
        error_message = f"Ошибка Redis: {e.__class__.__name__}: {str(e)}"
        print(f"DEBUG: {error_message}")
        raise HTTPException(status_code=500, detail=error_message)
        
    finally:
        # 4. Закрытие соединения:
        if r:
            await r.close() # Новый пакет redis использует r.close()