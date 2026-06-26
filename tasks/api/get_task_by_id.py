from uuid import UUID
from models import TaskElapsed
from asyncio import sleep, get_running_loop
from db import tasks
from random import uniform

async def get_task_by_id(task_id:UUID) -> TaskElapsed:
    loop = get_running_loop()
    start = loop.time()
    await sleep(uniform(0.1, 0.5))
    elapsed = loop.time() - start
    task = next((t for t in tasks if t.id == task_id), None)
    
    return TaskElapsed(task=task, elapsed=elapsed)