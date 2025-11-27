tasks = []
current_id = 1

def get_all_tasks():
    return tasks

def get_task_by_id(task_id): 
    for task in tasks:
        if task['id'] == task_id:
            return task
    return None

def create_task(title):
    global current_id
    
    task = {
        "id": current_id,
        "title": title.strip()
    }
    
    tasks.append(task)
    current_id += 1
    return task

def delete_task(task_id):
    global tasks
    for i, task in enumerate(tasks):
        if task['id'] == task_id:
            del tasks[i]
            return True
    return False