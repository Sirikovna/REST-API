from flask import jsonify, request
from data import (get_all_tasks, get_task_by_id, create_task, 
                 update_task, delete_task, task_exists, get_task_stats)

def configure_routes(app):
    """Настраивает маршруты для приложения Flask"""
    
    @app.route('/tasks', methods=['GET'])
    def get_tasks():
        """Возвращает список всех задач с возможностью фильтрации по статусу"""
        status_filter = request.args.get('status')
        
        if status_filter and status_filter not in ['pending', 'done']:
            return jsonify({"error": "Status must be 'pending' or 'done'"}), 400
        
        tasks = get_all_tasks(status_filter)
        return jsonify(tasks)
    
    @app.route('/tasks', methods=['POST'])
    def add_task():
        """Добавляет новую задачу"""
        try:
            data = request.get_json()
            
            if not data or 'title' not in data:
                return jsonify({"error": "Title is required"}), 400
            
            title = data['title']
            description = data.get('description')
            task = create_task(title, description)
            return jsonify(task), 201
            
        except ValueError as e:
            return jsonify({"error": str(e)}), 400
        except Exception as e:
            return jsonify({"error": "Invalid JSON"}), 400
    
    @app.route('/tasks/<int:task_id>', methods=['GET'])
    def get_task(task_id):
        """Возвращает задачу по ID"""
        task = get_task_by_id(task_id)
        if task:
            return jsonify(task)
        else:
            return jsonify({"error": "Task not found"}), 404
    
    @app.route('/tasks/<int:task_id>', methods=['PUT'])
    def modify_task(task_id):
        """Обновляет задачу"""
        try:
            if not task_exists(task_id):
                return jsonify({"error": "Task not found"}), 404
            
            data = request.get_json()
            if not data:
                return jsonify({"error": "No data provided"}), 400
            
            title = data.get('title')
            description = data.get('description')
            status = data.get('status')
            
            task = update_task(task_id, title, description, status)
            if task:
                return jsonify(task)
            else:
                return jsonify({"error": "Task not found"}), 404
                
        except ValueError as e:
            return jsonify({"error": str(e)}), 400
        except Exception as e:
            return jsonify({"error": "Invalid JSON"}), 400
    
    @app.route('/tasks/<int:task_id>', methods=['DELETE'])
    def remove_task(task_id):
        """Удаляет задачу по ID"""
        if delete_task(task_id):
            return jsonify({"message": "Task deleted successfully"})
        else:
            return jsonify({"error": "Task not found"}), 404
    
    @app.route('/tasks/stats', methods=['GET'])
    def tasks_stats():
        """Возвращает статистику по задачам"""
        stats = get_task_stats()
        return jsonify(stats)

    @app.route('/')
    def home():
        return jsonify({
            "message": "Tasks API",
            "endpoints": {
                "GET /tasks": "Get all tasks (optional: ?status=pending|done)",
                "POST /tasks": "Create new task",
                "GET /tasks/<id>": "Get task by ID",
                "PUT /tasks/<id>": "Update task by ID",
                "DELETE /tasks/<id>": "Delete task by ID",
                "GET /tasks/stats": "Get tasks statistics"
            }
        })