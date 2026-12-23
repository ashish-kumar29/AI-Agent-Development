


def validate_task(task):
       if not task:
              raise ValueError("Task cannot be empty")

       task = task.strip()
       if len(task)>500:
              raise ValueError("Task is too long")

       return task