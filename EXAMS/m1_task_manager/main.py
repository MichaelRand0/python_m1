import questionary
from models import Choice
from services import TaskService
from exceptions import TaskNotFoundError

taskService = TaskService()

while True:
    choice_str: str = questionary.select("Task manager", choices=taskService.get_choices()).ask()
    choice: Choice = Choice(choice_str)

    if choice == Choice.EXIT:
        break
    elif choice == Choice.ADD:
        name: str = questionary.text("Enter task name").ask()
        newTask = taskService.add(name)
        print(f"✓ Task added: [{taskService.tasks.index(newTask) + 1}] \"{name}\"")
    elif choice == Choice.LIST:
        TaskService.print_tasks(taskService.tasks)
    elif choice == Choice.LIST_ACTIVE:
        TaskService.print_tasks(taskService.active_tasks)
    elif choice == Choice.LIST_DONE:
        TaskService.print_tasks(taskService.done_tasks)
    elif choice == Choice.DONE:
        task_name: str = questionary.select("Select task to complete", choices=[task.name for task in taskService.active_tasks]).ask()
        marked_task = taskService.find_task_by_name(task_name)
        if marked_task:
            taskService.done(marked_task.id)
            print(f"✓ Task \"{task_name}\" marked as done")
        else:
            raise TaskNotFoundError()
            
    elif choice == Choice.DELETE:
        task_name: str = questionary.select("Select task to delete", choices=[task.name for task in taskService.tasks]).ask()
        marked_task = taskService.find_task_by_name(task_name)
        if marked_task:
            taskService.delete(marked_task.id)
            print(f"✓ Task \"{task_name}\" was deleted")
        else:
            raise TaskNotFoundError()