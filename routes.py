from fastapi import APIRouter
from fastapi.responses import JSONResponse
from . import simulator
router = APIRouter()

@router.get("/health")
async def health():
    return JSONResponse({"ok": True})

@router.post("/start")
async def start():
    simulator.running = True
    asyncio_task = simulator.ensure_loop()
    return {"started": True}

@router.post("/stop")
async def stop():
    simulator.running = False
    return {"stopped": True}

@router.get("/stats")
async def stats():
    return simulator.stats()
