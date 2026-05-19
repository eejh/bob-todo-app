"""
Comprehensive unit tests for Todo API endpoints
Tests all CRUD operations, error handling, and edge cases
"""
import pytest
import json
from app import app, db
from models import Todo


@pytest.fixture
def client():
    """Create a test client with a temporary database"""
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
            yield client
            db.session.remove()
            db.drop_all()


@pytest.fixture
def sample_todo(client):
    """Create a sample todo for testing"""
    with app.app_context():
        todo = Todo(
            title="Test Todo",
            description="Test Description",
            completed=False
        )
        db.session.add(todo)
        db.session.commit()
        return todo.id


class TestHealthEndpoint:
    """Tests for health check endpoint"""
    
    def test_health_check(self, client):
        """Test health check endpoint returns success"""
        response = client.get('/api/health')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['success'] is True
        assert data['data']['status'] == 'healthy'


class TestRootEndpoint:
    """Tests for root endpoint"""
    
    def test_root_endpoint(self, client):
        """Test root endpoint returns API information"""
        response = client.get('/')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'message' in data
        assert 'endpoints' in data
        assert data['message'] == 'Todo API'


class TestGetTodos:
    """Tests for GET /api/todos endpoint"""
    
    def test_get_empty_todos(self, client):
        """Test getting todos when database is empty"""
        response = client.get('/api/todos')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['success'] is True
        assert data['data'] == []
    
    def test_get_todos_with_data(self, client, sample_todo):
        """Test getting todos when database has data"""
        response = client.get('/api/todos')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['success'] is True
        assert len(data['data']) == 1
        assert data['data'][0]['title'] == "Test Todo"
        assert data['data'][0]['completed'] is False
    
    def test_get_multiple_todos(self, client):
        """Test getting multiple todos"""
        with app.app_context():
            # Create multiple todos
            for i in range(3):
                todo = Todo(title=f"Todo {i}", description=f"Description {i}")
                db.session.add(todo)
            db.session.commit()
        
        response = client.get('/api/todos')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['success'] is True
        assert len(data['data']) == 3


class TestGetSingleTodo:
    """Tests for GET /api/todos/<id> endpoint"""
    
    def test_get_existing_todo(self, client, sample_todo):
        """Test getting a single existing todo"""
        response = client.get(f'/api/todos/{sample_todo}')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['success'] is True
        assert data['data']['id'] == sample_todo
        assert data['data']['title'] == "Test Todo"
    
    def test_get_nonexistent_todo(self, client):
        """Test getting a todo that doesn't exist"""
        response = client.get('/api/todos/999')
        assert response.status_code == 404
        data = json.loads(response.data)
        assert data['success'] is False
        assert 'not found' in data['error'].lower()
    
    def test_get_todo_with_invalid_id(self, client):
        """Test getting a todo with invalid ID format"""
        response = client.get('/api/todos/invalid')
        assert response.status_code == 404  # Flask returns 404 for invalid route


class TestCreateTodo:
    """Tests for POST /api/todos endpoint"""
    
    def test_create_todo_with_title_only(self, client):
        """Test creating a todo with only title"""
        response = client.post(
            '/api/todos',
            data=json.dumps({'title': 'New Todo'}),
            content_type='application/json'
        )
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['success'] is True
        assert data['data']['title'] == 'New Todo'
        assert data['data']['description'] is None
        assert data['data']['completed'] is False
        assert 'id' in data['data']
        assert 'created_at' in data['data']
    
    def test_create_todo_with_title_and_description(self, client):
        """Test creating a todo with title and description"""
        response = client.post(
            '/api/todos',
            data=json.dumps({
                'title': 'New Todo',
                'description': 'Detailed description'
            }),
            content_type='application/json'
        )
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['success'] is True
        assert data['data']['title'] == 'New Todo'
        assert data['data']['description'] == 'Detailed description'
    
    def test_create_todo_without_title(self, client):
        """Test creating a todo without title (should fail)"""
        response = client.post(
            '/api/todos',
            data=json.dumps({'description': 'No title'}),
            content_type='application/json'
        )
        assert response.status_code == 400
        data = json.loads(response.data)
        assert data['success'] is False
        assert 'title' in data['error'].lower()
    
    def test_create_todo_with_empty_title(self, client):
        """Test creating a todo with empty title (should fail)"""
        response = client.post(
            '/api/todos',
            data=json.dumps({'title': '   '}),
            content_type='application/json'
        )
        assert response.status_code == 400
        data = json.loads(response.data)
        assert data['success'] is False
        assert 'empty' in data['error'].lower()
    
    def test_create_todo_with_no_data(self, client):
        """Test creating a todo with no JSON data"""
        response = client.post(
            '/api/todos',
            data='',
            content_type='application/json'
        )
        assert response.status_code == 400
        data = json.loads(response.data)
        assert data['success'] is False
    
    def test_create_todo_with_whitespace_trimming(self, client):
        """Test that whitespace is trimmed from title and description"""
        response = client.post(
            '/api/todos',
            data=json.dumps({
                'title': '  Trimmed Title  ',
                'description': '  Trimmed Description  '
            }),
            content_type='application/json'
        )
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['data']['title'] == 'Trimmed Title'
        assert data['data']['description'] == 'Trimmed Description'
    
    def test_create_todo_with_empty_description(self, client):
        """Test creating a todo with empty description (should be None)"""
        response = client.post(
            '/api/todos',
            data=json.dumps({
                'title': 'Todo',
                'description': '   '
            }),
            content_type='application/json'
        )
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['data']['description'] is None


class TestUpdateTodo:
    """Tests for PUT /api/todos/<id> endpoint"""
    
    def test_update_todo_title(self, client, sample_todo):
        """Test updating todo title"""
        response = client.put(
            f'/api/todos/{sample_todo}',
            data=json.dumps({'title': 'Updated Title'}),
            content_type='application/json'
        )
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['success'] is True
        assert data['data']['title'] == 'Updated Title'
        assert data['data']['description'] == 'Test Description'
    
    def test_update_todo_description(self, client, sample_todo):
        """Test updating todo description"""
        response = client.put(
            f'/api/todos/{sample_todo}',
            data=json.dumps({'description': 'Updated Description'}),
            content_type='application/json'
        )
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['success'] is True
        assert data['data']['description'] == 'Updated Description'
        assert data['data']['title'] == 'Test Todo'
    
    def test_update_todo_completed_status(self, client, sample_todo):
        """Test updating todo completed status"""
        response = client.put(
            f'/api/todos/{sample_todo}',
            data=json.dumps({'completed': True}),
            content_type='application/json'
        )
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['success'] is True
        assert data['data']['completed'] is True
    
    def test_update_multiple_fields(self, client, sample_todo):
        """Test updating multiple fields at once"""
        response = client.put(
            f'/api/todos/{sample_todo}',
            data=json.dumps({
                'title': 'New Title',
                'description': 'New Description',
                'completed': True
            }),
            content_type='application/json'
        )
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['success'] is True
        assert data['data']['title'] == 'New Title'
        assert data['data']['description'] == 'New Description'
        assert data['data']['completed'] is True
    
    def test_update_nonexistent_todo(self, client):
        """Test updating a todo that doesn't exist"""
        response = client.put(
            '/api/todos/999',
            data=json.dumps({'title': 'Updated'}),
            content_type='application/json'
        )
        assert response.status_code == 404
        data = json.loads(response.data)
        assert data['success'] is False
        assert 'not found' in data['error'].lower()
    
    def test_update_with_empty_title(self, client, sample_todo):
        """Test updating with empty title (should fail)"""
        response = client.put(
            f'/api/todos/{sample_todo}',
            data=json.dumps({'title': '   '}),
            content_type='application/json'
        )
        assert response.status_code == 400
        data = json.loads(response.data)
        assert data['success'] is False
        assert 'empty' in data['error'].lower()
    
    def test_update_with_no_data(self, client, sample_todo):
        """Test updating with no data (should fail)"""
        response = client.put(
            f'/api/todos/{sample_todo}',
            data='',
            content_type='application/json'
        )
        assert response.status_code == 400
        data = json.loads(response.data)
        assert data['success'] is False
    
    def test_update_completed_with_invalid_type(self, client, sample_todo):
        """Test updating completed with non-boolean value"""
        response = client.put(
            f'/api/todos/{sample_todo}',
            data=json.dumps({'completed': 'yes'}),
            content_type='application/json'
        )
        assert response.status_code == 400
        data = json.loads(response.data)
        assert data['success'] is False
        assert 'boolean' in data['error'].lower()
    
    def test_update_with_whitespace_trimming(self, client, sample_todo):
        """Test that whitespace is trimmed during update"""
        response = client.put(
            f'/api/todos/{sample_todo}',
            data=json.dumps({
                'title': '  Trimmed  ',
                'description': '  Also Trimmed  '
            }),
            content_type='application/json'
        )
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['data']['title'] == 'Trimmed'
        assert data['data']['description'] == 'Also Trimmed'


class TestDeleteTodo:
    """Tests for DELETE /api/todos/<id> endpoint"""
    
    def test_delete_existing_todo(self, client, sample_todo):
        """Test deleting an existing todo"""
        response = client.delete(f'/api/todos/{sample_todo}')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['success'] is True
        assert 'deleted' in data['data']['message'].lower()
        
        # Verify todo is actually deleted
        get_response = client.get(f'/api/todos/{sample_todo}')
        assert get_response.status_code == 404
    
    def test_delete_nonexistent_todo(self, client):
        """Test deleting a todo that doesn't exist"""
        response = client.delete('/api/todos/999')
        assert response.status_code == 404
        data = json.loads(response.data)
        assert data['success'] is False
        assert 'not found' in data['error'].lower()
    
    def test_delete_todo_twice(self, client, sample_todo):
        """Test deleting the same todo twice"""
        # First deletion should succeed
        response1 = client.delete(f'/api/todos/{sample_todo}')
        assert response1.status_code == 200
        
        # Second deletion should fail
        response2 = client.delete(f'/api/todos/{sample_todo}')
        assert response2.status_code == 404


class TestIntegrationScenarios:
    """Integration tests for complete workflows"""
    
    def test_complete_crud_workflow(self, client):
        """Test complete CRUD workflow: Create, Read, Update, Delete"""
        # Create
        create_response = client.post(
            '/api/todos',
            data=json.dumps({'title': 'Workflow Todo', 'description': 'Test'}),
            content_type='application/json'
        )
        assert create_response.status_code == 201
        todo_id = json.loads(create_response.data)['data']['id']
        
        # Read
        read_response = client.get(f'/api/todos/{todo_id}')
        assert read_response.status_code == 200
        
        # Update
        update_response = client.put(
            f'/api/todos/{todo_id}',
            data=json.dumps({'completed': True}),
            content_type='application/json'
        )
        assert update_response.status_code == 200
        assert json.loads(update_response.data)['data']['completed'] is True
        
        # Delete
        delete_response = client.delete(f'/api/todos/{todo_id}')
        assert delete_response.status_code == 200
        
        # Verify deletion
        verify_response = client.get(f'/api/todos/{todo_id}')
        assert verify_response.status_code == 404
    
    def test_multiple_todos_management(self, client):
        """Test managing multiple todos"""
        # Create multiple todos
        todo_ids = []
        for i in range(5):
            response = client.post(
                '/api/todos',
                data=json.dumps({'title': f'Todo {i}'}),
                content_type='application/json'
            )
            todo_ids.append(json.loads(response.data)['data']['id'])
        
        # Get all todos
        response = client.get('/api/todos')
        assert len(json.loads(response.data)['data']) == 5
        
        # Mark some as completed
        for i in [0, 2, 4]:
            client.put(
                f'/api/todos/{todo_ids[i]}',
                data=json.dumps({'completed': True}),
                content_type='application/json'
            )
        
        # Delete one todo
        client.delete(f'/api/todos/{todo_ids[0]}')
        
        # Verify final state
        response = client.get('/api/todos')
        todos = json.loads(response.data)['data']
        assert len(todos) == 4
        completed_count = sum(1 for t in todos if t['completed'])
        assert completed_count == 2


class TestErrorHandling:
    """Tests for error handling and edge cases"""
    
    def test_invalid_json(self, client):
        """Test sending invalid JSON"""
        response = client.post(
            '/api/todos',
            data='invalid json',
            content_type='application/json'
        )
        assert response.status_code == 400
    
    def test_missing_content_type(self, client):
        """Test request without content-type header"""
        response = client.post(
            '/api/todos',
            data=json.dumps({'title': 'Test'})
        )
        # Should still work or return appropriate error
        assert response.status_code in [201, 400, 415]
    
    def test_very_long_title(self, client):
        """Test creating todo with very long title"""
        long_title = 'A' * 300
        response = client.post(
            '/api/todos',
            data=json.dumps({'title': long_title}),
            content_type='application/json'
        )
        # Should either succeed or fail gracefully
        assert response.status_code in [201, 400]
    
    def test_special_characters_in_title(self, client):
        """Test creating todo with special characters"""
        response = client.post(
            '/api/todos',
            data=json.dumps({'title': '🎉 Special <>&" Characters'}),
            content_type='application/json'
        )
        assert response.status_code == 201
        data = json.loads(response.data)
        assert '🎉' in data['data']['title']

# Made with Bob
