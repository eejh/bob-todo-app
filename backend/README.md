# Todo Application - Backend

Flask-based REST API for a simple todo application.

## Features

- RESTful API with CRUD operations
- SQLite database with SQLAlchemy ORM
- CORS enabled for frontend integration
- Input validation and error handling
- Automatic timestamp tracking

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

## Installation

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:
- On macOS/Linux:
  ```bash
  source venv/bin/activate
  ```
- On Windows:
  ```bash
  venv\Scripts\activate
  ```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

1. Make sure your virtual environment is activated

2. Run the Flask application:
```bash
python app.py
```

3. The API will be available at: `http://localhost:5000`

## API Endpoints

### Get All Todos
```
GET /api/todos
```

### Get Single Todo
```
GET /api/todos/<id>
```

### Create Todo
```
POST /api/todos
Content-Type: application/json

{
  "title": "Buy groceries",
  "description": "Milk, eggs, bread"
}
```

### Update Todo
```
PUT /api/todos/<id>
Content-Type: application/json

{
  "title": "Updated title",
  "description": "Updated description",
  "completed": true
}
```

### Delete Todo
```
DELETE /api/todos/<id>
```

### Health Check
```
GET /api/health
```

## Testing with curl

Create a todo:
```bash
curl -X POST http://localhost:5000/api/todos \
  -H "Content-Type: application/json" \
  -d '{"title":"Test Todo","description":"This is a test"}'
```

Get all todos:
```bash
curl http://localhost:5000/api/todos
```

Update a todo:
```bash
curl -X PUT http://localhost:5000/api/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"completed":true}'
```

Delete a todo:
```bash
curl -X DELETE http://localhost:5000/api/todos/1
```

## Project Structure

```
backend/
├── app.py              # Main Flask application
├── models.py           # Database models
├── database.py         # Database initialization
├── requirements.txt    # Python dependencies
├── instance/           # Database files (auto-generated)
│   └── todos.db
└── tests/              # Test files
```

## Database Schema

### Todo Table
| Column | Type | Constraints |
|--------|------|-------------|
| id | INTEGER | PRIMARY KEY, AUTOINCREMENT |
| title | STRING(200) | NOT NULL |
| description | TEXT | NULL |
| completed | BOOLEAN | DEFAULT FALSE |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP |

## Development

The application runs in debug mode by default, which provides:
- Auto-reload on code changes
- Detailed error messages
- Interactive debugger

For production deployment, set `debug=False` in `app.py`.

## Troubleshooting

### Port already in use
If port 5000 is already in use, you can change it in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Database issues
If you encounter database issues, delete the `instance/todos.db` file and restart the application. The database will be recreated automatically.

### Import errors
Make sure your virtual environment is activated and all dependencies are installed:
```bash
pip install -r requirements.txt