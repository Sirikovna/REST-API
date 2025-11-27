tasks = []
current_id = 1

def get_all_tasks(status_filter=None):
    """Возвращает список всех задач с опциональной фильтрацией по статусу"""
    if status_filter:
        return [task for task in tasks if task['status'] == status_filter]
    return tasks

def get_task_by_id(task_id):
    """Находит задачу по ID"""
    for task in tasks:
        if task['id'] == task_id:
            return task
    return None

def create_task(title, description=None):
    """Создает новую задачу"""
    global current_id
    
    if not title or not title.strip():
        raise ValueError("Title cannot be empty")
    
    task = {
        "id": current_id,
        "title": title.strip(),
        "description": description.strip() if description else "",
        "status": "pending"
    }
    
    tasks.append(task)
    current_id += 1
    return task

def update_task(task_id, title=None, description=None, status=None):
    """Обновляет задачу"""
    task = get_task_by_id(task_id)
    if not task:
        return None
    
    if title is not None:
        if not title.strip():
            raise ValueError("Title cannot be empty")
        task['title'] = title.strip()
    
    if description is not None:
        task['description'] = description.strip() if description else ""
    
    if status is not None:
        if status not in ['pending', 'done']:
            raise ValueError("Status must be 'pending' or 'done'")
        task['status'] = status
    
    return task

def delete_task(task_id):
    """Удаляет задачу по ID"""
    global tasks
    task = get_task_by_id(task_id)
    if task:
        tasks = [t for t in tasks if t['id'] != task_id]
        return True
    return False

def task_exists(task_id):
    """Проверяет существование задачи по ID"""
    return any(task['id'] == task_id for task in tasks)

def get_task_stats():
    """Возвращает статистику по задачам"""
    stats = {
        "pending": 0,
        "done": 0,
        "total": len(tasks)
    }
    
    for task in tasks:
        stats[task['status']] += 1
    
    return stats