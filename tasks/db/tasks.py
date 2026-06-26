from models import Task

tasks = [
    Task(name="Wake up"),
    Task(name="Make breakfast"),
    Task(name="Study Python for 2 hours"),
    Task(name="Workout"),
    Task(name="Work on project for 1 hour"),
    Task(name="Walk the dog"),
]

for i, task in enumerate(tasks, start=1):
    task.id = i