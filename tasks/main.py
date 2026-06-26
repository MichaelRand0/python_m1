from api import get_all_tasks_by_id
from asyncio import run

async def get_daily_tasks():
    return await get_all_tasks_by_id([1, 2, 3, 4, 5])

daily_tasks = run(get_daily_tasks())

print(f"list elapsed: {daily_tasks['elapsed']}")

for t in daily_tasks['tasks']:
    print(f"task: {t['task'].name}, elapsed: {t['elapsed']}")