import requests

BASE_URL = "http://localhost:5000"

def test_api():
    """Тестирует все endpoints API"""
    
    # 1. Получить информацию о API 
    print("1. Получение информации о API:")
    response = requests.get(BASE_URL)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}\n")
    
    # 2. Создать несколько задач
    print("2. Создание задач:")
    tasks_data = [
        {"title": "Купить молоко", "description": "Сходить в магазин за молоком"},
        {"title": "Сделать лабораторную работу", "description": "Завершить ПР 10 по Flask"},
        {"title": "Прочитать книгу", "description": "Дочитать главу 5"}
    ]
    
    created_tasks = []
    for task_data in tasks_data:
        response = requests.post(f"{BASE_URL}/tasks", json=task_data)
        created_task = response.json()
        created_tasks.append(created_task)
        print(f"Created: {created_task}")
    print()
    
    # 3. Получить все задачи
    print("3. Получение всех задач:")
    response = requests.get(f"{BASE_URL}/tasks")
    tasks = response.json()
    print(f"Status: {response.status_code}")
    print(f"Total tasks: {len(tasks)}")
    for task in tasks:
        print(f"  - {task}")
    print()
    
    # 4. Получить задачу по ID
    print("4. Получение задачи по ID:")
    task_id = created_tasks[0]['id']
    response = requests.get(f"{BASE_URL}/tasks/{task_id}")
    print(f"Status: {response.status_code}")
    print(f"Task: {response.json()}\n")
    
    # 5. Обновить задачу (отметить как выполненную)
    print("5. Обновление задачи:")
    update_data = {
        "title": "Купить молоко и хлеб",
        "status": "done"
    }
    response = requests.put(f"{BASE_URL}/tasks/{task_id}", json=update_data)
    print(f"Status: {response.status_code}")
    print(f"Updated task: {response.json()}\n")
    
    # 6. Фильтрация задач по статусу
    print("6. Фильтрация задач по статусу 'done':")
    response = requests.get(f"{BASE_URL}/tasks?status=done")
    done_tasks = response.json()
    print(f"Status: {response.status_code}")
    print(f"Done tasks: {len(done_tasks)}")
    for task in done_tasks:
        print(f"  - {task}")
    print()
    
    # 7. Получить статистику
    print("7. Получение статистики:")
    response = requests.get(f"{BASE_URL}/tasks/stats")
    stats = response.json()
    print(f"Status: {response.status_code}")
    print(f"Statistics: {stats}\n")
    
    # 8. Удалить задачу
    print("8. Удаление задачи:")
    task_to_delete = created_tasks[1]['id']
    response = requests.delete(f"{BASE_URL}/tasks/{task_to_delete}")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}\n")
    
    # 9. Проверить итоговую статистику
    print("9. Итоговая статистика:")
    response = requests.get(f"{BASE_URL}/tasks/stats")
    final_stats = response.json()
    print(f"Final stats: {final_stats}\n")

if __name__ == "__main__":
    test_api()