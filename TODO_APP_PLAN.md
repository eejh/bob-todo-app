# Todo Application - Technical Plan

## Project Overview
A simple todo application with Python Flask backend and vanilla JavaScript frontend, using SQLite for data persistence.

---

## 1. Project Directory Structure

```
todo-app/
├── backend/
│   ├── app.py                 # Main Flask application
│   ├── models.py              # Database models
│   ├── config.py              # Configuration settings
│   ├── requirements.txt       # Python dependencies
│   ├── instance/
│   │   └── todos.db          # SQLite database (auto-generated)
│   └── tests/
│       └── test_api.py       # API tests
├── frontend/
│   ├── index.html            # Main HTML page
│   ├── css/
│   │   └── style.css         # Styling
│   ├── js/
│   │   ├── app.js            # Main application logic
│   │   └── api.js            # API communication layer
│   └── assets/
│       └── favicon.ico       # Optional favicon
├── .gitignore                # Git ignore file
└── README.md                 # Project documentation
```

---

## 2. API Endpoints

### Base URL: `http://localhost:5000/api`

| Method | Endpoint | Description | Request Body | Response |
|--------|----------|-------------|--------------|----------|
| GET | `/todos` | Get all todos | None | `[{id, title, description, completed, created_at}]` |
| GET | `/todos/<id>` | Get single todo | None | `{id, title, description, completed, created_at}` |
| POST | `/todos` | Create new todo | `{title, description?}` | `{id, title, description, completed, created_at}` |
| PUT | `/todos/<id>` | Update todo | `{title?, description?, completed?}` | `{id, title, description, completed, created_at}` |
| DELETE | `/todos/<id>` | Delete todo | None | `{message: "Todo deleted"}` |

### API Response Format

**Success Response:**
```json
{
  "success": true,
  "data": { ... }
}
```

**Error Response:**
```json
{
  "success": false,
  "error": "Error message"
}
```

### Example API Calls

**Create Todo:**
```bash
POST /api/todos
Content-Type: application/json

{
  "title": "Buy groceries",
  "description": "Milk, eggs, bread"
}
```

**Update Todo:**
```bash
PUT /api/todos/1
Content-Type: application/json

{
  "completed": true
}
```

---

## 3. Database Schema

### Table: `todos`

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique identifier |
| title | TEXT | NOT NULL | Todo title (required) |
| description | TEXT | NULL | Optional description |
| completed | BOOLEAN | DEFAULT FALSE | Completion status |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | Creation timestamp |
| updated_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | Last update timestamp |

### SQL Schema:
```sql
CREATE TABLE todos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    completed BOOLEAN DEFAULT 0,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

---

## 4. Technology Stack

### Backend
- **Python 3.8+** - Programming language
- **Flask 3.0+** - Web framework
- **Flask-CORS** - Handle Cross-Origin Resource Sharing
- **SQLAlchemy** - ORM for database operations
- **Flask-SQLAlchemy** - Flask integration for SQLAlchemy
- **SQLite** - Database (file-based, no setup required)

### Frontend
- **HTML5** - Structure
- **CSS3** - Styling (with Flexbox/Grid)
- **Vanilla JavaScript (ES6+)** - Logic and interactivity
- **Fetch API** - HTTP requests to backend

### Development Tools
- **Python venv** - Virtual environment
- **pip** - Package manager
- **Git** - Version control

---

## 5. Implementation Plan

### Phase 1: Backend Setup
1. Create project directory structure
2. Set up Python virtual environment
3. Install Flask and dependencies
4. Create [`config.py`](backend/config.py) with database configuration
5. Create [`models.py`](backend/models.py) with Todo model
6. Create [`app.py`](backend/app.py) with Flask app and API routes
7. Initialize database and test endpoints

### Phase 2: Frontend Setup
1. Create [`index.html`](frontend/index.html) with todo list UI
2. Create [`style.css`](frontend/css/style.css) for styling
3. Create [`api.js`](frontend/js/api.js) for API communication
4. Create [`app.js`](frontend/js/app.js) for UI logic and event handlers
5. Test frontend-backend integration

### Phase 3: Testing & Documentation
1. Test all CRUD operations
2. Handle error cases
3. Create [`README.md`](README.md) with setup instructions
4. Add [`requirements.txt`](backend/requirements.txt)
5. Create [`.gitignore`](.gitignore)

---

## 6. Key Features

### Backend Features
- RESTful API design
- CORS enabled for frontend communication
- Input validation
- Error handling with appropriate HTTP status codes
- SQLite database with SQLAlchemy ORM
- Automatic timestamp tracking

### Frontend Features
- Clean, responsive UI
- Add new todos with title and description
- Mark todos as complete/incomplete
- Edit existing todos
- Delete todos
- Filter todos (All/Active/Completed)
- Real-time updates without page refresh
- Error handling and user feedback

---

## 7. Architecture Diagram

```mermaid
graph TB
    A[Browser/Frontend] -->|HTTP Requests| B[Flask Backend]
    B -->|CORS Enabled| A
    B -->|SQLAlchemy ORM| C[SQLite Database]
    C -->|Query Results| B
    
    subgraph Frontend
        A1[index.html] --> A2[app.js]
        A2 --> A3[api.js]
        A4[style.css] --> A1
    end
    
    subgraph Backend
        B1[app.py] --> B2[models.py]
        B2 --> B3[config.py]
    end
    
    subgraph Database
        C1[todos table]
    end
```

---

## 8. API Flow Example

```mermaid
sequenceDiagram
    participant User
    participant Frontend
    participant Flask API
    participant SQLite DB
    
    User->>Frontend: Click Add Todo
    Frontend->>Flask API: POST /api/todos
    Flask API->>SQLite DB: INSERT INTO todos
    SQLite DB-->>Flask API: Return new todo
    Flask API-->>Frontend: JSON response
    Frontend-->>User: Display new todo
    
    User->>Frontend: Click Complete
    Frontend->>Flask API: PUT /api/todos/1
    Flask API->>SQLite DB: UPDATE todos SET completed=1
    SQLite DB-->>Flask API: Confirm update
    Flask API-->>Frontend: JSON response
    Frontend-->>User: Update UI
```

---

## 9. Dependencies

### Backend (`requirements.txt`)
```
Flask==3.0.0
Flask-CORS==4.0.0
Flask-SQLAlchemy==3.1.1
SQLAlchemy==2.0.23
```

### Frontend
No external dependencies - uses vanilla JavaScript and native browser APIs.

---

## 10. Running the Application

### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
Backend runs on: `http://localhost:5000`

### Frontend
```bash
cd frontend
# Open index.html in browser or use a simple HTTP server:
python -m http.server 8000
```
Frontend runs on: `http://localhost:8000`

---

## 11. Next Steps

After plan approval, the implementation will proceed in this order:

1. **Backend Development**
   - Set up Flask application structure
   - Implement database models
   - Create API endpoints
   - Test with tools like Postman or curl

2. **Frontend Development**
   - Build HTML structure
   - Style with CSS
   - Implement JavaScript functionality
   - Connect to backend API

3. **Integration & Testing**
   - Test all CRUD operations
   - Handle edge cases
   - Ensure proper error handling
   - Document setup process

---

## 12. Future Enhancements (Optional)

- User authentication
- Multiple todo lists/categories
- Due dates and reminders
- Priority levels
- Search and filter functionality
- Dark mode toggle
- Data export/import
- Drag-and-drop reordering