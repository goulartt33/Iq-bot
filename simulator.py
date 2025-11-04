import asyncio
import random
import time
from .core.strategy import compute_signal

running = False
_task = None
_stats = {"wins":0,"loss":0,"trades":0,"pl":0.0}

def stats():
    return _stats

def ensure_loop():
    global _task
    if _task is None or _task.done():
        _task = asyncio.create_task(loop())
    return _task

async def loop():
    global _stats
    while running:
        # simulate fetching candles and decide
        price = 1.0 + random.uniform(-0.002,0.002)
        signal, reason = compute_signal(price)
        # simulate trade outcome
        outcome = random.choice(["win"]*6 + ["loss"]*4)
        amount = 1.0
        if outcome == "win":
            _stats["wins"] += 1
            _stats["pl"] += amount * 0.8
        else:
            _stats["loss"] += 1
            _stats["pl"] -= amount
        _stats["trades"] += 1
        print("Sim trade", signal, reason, outcome)
        await asyncio.sleep(5)
