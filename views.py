from flask import jsonify, request
from data import get_all_tasks, get_task_by_id, create_task, delete_task

def configure_routes(app):
    
    @app.route('/api/tasks', methods=['GET']) 
    def get_tasks_api():
        """API: Получить все задачи (JSON)"""
        tasks = get_all_tasks()
        return jsonify(tasks)
    
    @app.route('/api/tasks', methods=['POST'])
    def add_task_api():
        """API: Добавить новую задачу (JSON)"""
        try:
            data = request.get_json()
            
            if not data or 'title' not in data:
                return jsonify({"error": "Title is required"}), 400
            
            title = data['title']
            if not title.strip():
                return jsonify({"error": "Title cannot be empty"}), 400
            
            task = create_task(title)
            return jsonify(task), 201
            
        except Exception as e:
            return jsonify({"error": "Invalid JSON"}), 400
    
    @app.route('/api/tasks/<int:task_id>', methods=['GET'])
    def get_task_api(task_id):
        """API: Получить задачу по ID (JSON)"""
        task = get_task_by_id(task_id)
        if task:
            return jsonify(task)
        else:
            return jsonify({"error": "Task not found"}), 404
    
    @app.route('/api/tasks/<int:task_id>', methods=['DELETE'])
    def remove_task_api(task_id):
        """API: Удалить задачу по ID (JSON)"""
        if delete_task(task_id):
            return jsonify({"message": "Task deleted successfully"})
        else:
            return jsonify({"error": "Task not found"}), 404
    
    # HTML endpoints для интерфейса
    @app.route('/tasks', methods=['GET'])
    def get_tasks_html():
        """HTML: Получить все задачи (для интерфейса)"""
        tasks = get_all_tasks()
        return jsonify(tasks)
    
    @app.route('/tasks', methods=['POST'])
    def add_task_html():
        """HTML: Добавить новую задачу (для интерфейса)"""
        try:
            data = request.get_json()
            
            if not data or 'title' not in data:
                return jsonify({"error": "Title is required"}), 400
            
            title = data['title']
            if not title.strip():
                return jsonify({"error": "Title cannot be empty"}), 400
            
            task = create_task(title)
            return jsonify(task), 201
            
        except Exception as e:
            return jsonify({"error": "Invalid JSON"}), 400
    
    @app.route('/tasks/<int:task_id>', methods=['GET'])
    def get_task_html(task_id):
        """HTML: Получить задачу по ID (для интерфейса)"""
        task = get_task_by_id(task_id)
        if task:
            return jsonify(task)
        else:
            return jsonify({"error": "Task not found"}), 404
    
    @app.route('/tasks/<int:task_id>', methods=['DELETE'])
    def remove_task_html(task_id):
        """HTML: Удалить задачу по ID (для интерфейса)"""
        if delete_task(task_id):
            return jsonify({"message": "Task deleted successfully"})
        else:
            return jsonify({"error": "Task not found"}), 404