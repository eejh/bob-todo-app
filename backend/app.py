"""
Flask Todo Application - Main application file
"""
from flask import Flask, request, jsonify
from flask_cors import CORS
from database import db, init_db
from models import Todo


# Initialize Flask app
app = Flask(__name__)

# Configuration
import os
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'instance', 'todos.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JSON_SORT_KEYS'] = False

# Ensure instance folder exists
instance_path = os.path.join(basedir, 'instance')
os.makedirs(instance_path, exist_ok=True)

# Enable CORS for all routes
CORS(app)

# Initialize database
init_db(app)


# Helper function for error responses
def error_response(message, status_code=400):
    """Create a standardized error response"""
    return jsonify({
        'success': False,
        'error': message
    }), status_code


def success_response(data, status_code=200):
    """Create a standardized success response"""
    return jsonify({
        'success': True,
        'data': data
    }), status_code


# API Routes

@app.route('/api/todos', methods=['GET'])
def get_todos():
    """
    Get all todos
    
    Returns:
        JSON: List of all todos
    """
    try:
        todos = Todo.query.order_by(Todo.created_at.desc()).all()
        return success_response([todo.to_dict() for todo in todos])
    except Exception as e:
        return error_response(f"Error fetching todos: {str(e)}", 500)


@app.route('/api/todos/<int:todo_id>', methods=['GET'])
def get_todo(todo_id):
    """
    Get a single todo by ID
    
    Args:
        todo_id: ID of the todo to retrieve
        
    Returns:
        JSON: Todo object or error message
    """
    try:
        todo = Todo.query.get(todo_id)
        if not todo:
            return error_response(f"Todo with id {todo_id} not found", 404)
        return success_response(todo.to_dict())
    except Exception as e:
        return error_response(f"Error fetching todo: {str(e)}", 500)


@app.route('/api/todos', methods=['POST'])
def create_todo():
    """
    Create a new todo
    
    Request Body:
        title (required): Todo title
        description (optional): Todo description
        
    Returns:
        JSON: Created todo object
    """
    try:
        data = request.get_json()
        
        # Validate required fields
        if not data or 'title' not in data:
            return error_response("Title is required", 400)
        
        if not data['title'].strip():
            return error_response("Title cannot be empty", 400)
        
        # Create new todo
        new_todo = Todo(
            title=data['title'].strip(),
            description=data.get('description', '').strip() or None,
            completed=False
        )
        
        db.session.add(new_todo)
        db.session.commit()
        
        return success_response(new_todo.to_dict(), 201)
    except Exception as e:
        db.session.rollback()
        return error_response(f"Error creating todo: {str(e)}", 500)


@app.route('/api/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    """
    Update an existing todo
    
    Args:
        todo_id: ID of the todo to update
        
    Request Body:
        title (optional): New title
        description (optional): New description
        completed (optional): New completion status
        
    Returns:
        JSON: Updated todo object
    """
    try:
        todo = Todo.query.get(todo_id)
        if not todo:
            return error_response(f"Todo with id {todo_id} not found", 404)
        
        data = request.get_json()
        if not data:
            return error_response("No data provided", 400)
        
        # Update fields if provided
        if 'title' in data:
            if not data['title'].strip():
                return error_response("Title cannot be empty", 400)
            todo.title = data['title'].strip()
        
        if 'description' in data:
            todo.description = data['description'].strip() or None
        
        if 'completed' in data:
            if not isinstance(data['completed'], bool):
                return error_response("Completed must be a boolean", 400)
            todo.completed = data['completed']
        
        db.session.commit()
        
        return success_response(todo.to_dict())
    except Exception as e:
        db.session.rollback()
        return error_response(f"Error updating todo: {str(e)}", 500)


@app.route('/api/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    """
    Delete a todo
    
    Args:
        todo_id: ID of the todo to delete
        
    Returns:
        JSON: Success message
    """
    try:
        todo = Todo.query.get(todo_id)
        if not todo:
            return error_response(f"Todo with id {todo_id} not found", 404)
        
        db.session.delete(todo)
        db.session.commit()
        
        return success_response({'message': f'Todo {todo_id} deleted successfully'})
    except Exception as e:
        db.session.rollback()
        return error_response(f"Error deleting todo: {str(e)}", 500)


# Health check endpoint
@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return success_response({'status': 'healthy', 'message': 'Todo API is running'})


# Root endpoint
@app.route('/')
def index():
    """Root endpoint with API information"""
    return jsonify({
        'message': 'Todo API',
        'version': '1.0.0',
        'endpoints': {
            'GET /api/todos': 'Get all todos',
            'GET /api/todos/<id>': 'Get a single todo',
            'POST /api/todos': 'Create a new todo',
            'PUT /api/todos/<id>': 'Update a todo',
            'DELETE /api/todos/<id>': 'Delete a todo',
            'GET /api/health': 'Health check'
        }
    })


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

# Made with Bob
