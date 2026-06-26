from uuid import UUID
from models import TaskListElapsed
from asyncio import gather, get_event_loop
from api.get_task_by_id import get_task_by_id

async def get_all_tasks_by_id(ids: list[UUID]) -> TaskListElapsed:
    loop = get_event_loop()
    start = loop.time()
    tasks = await gather(
        *(get_task_by_id(id) for id in ids),
        return_exceptions=True
    )
    elapsed = loop.time() - start

    return TaskListElapsed(tasks=tasks, elapsed=elapsed)