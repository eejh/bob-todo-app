# Todo Application

A full-stack todo application with a Python Flask backend and vanilla JavaScript frontend. Features a modern, responsive design with complete CRUD operations.

![Todo App](https://img.shields.io/badge/Python-3.13-blue)
![Flask](https://img.shields.io/badge/Flask-3.1.0-green)
![JavaScript](https://img.shields.io/badge/JavaScript-ES6+-yellow)
![License](https://img.shields.io/badge/License-MIT-purple)

## 🌟 Features

### Backend
- ✅ RESTful API with Flask
- ✅ SQLite database with SQLAlchemy ORM
- ✅ CORS enabled for frontend integration
- ✅ Comprehensive input validation
- ✅ Error handling with proper HTTP status codes
- ✅ Automatic timestamp tracking
- ✅ Unit tests with 90%+ code coverage

### Frontend
- ✅ Modern, responsive UI design
- ✅ Real-time updates without page refresh
- ✅ Filter todos (All, Active, Completed)
- ✅ Edit todos with modal dialog
- ✅ Delete with confirmation
- ✅ Toast notifications
- ✅ Mobile-friendly design
- ✅ No external dependencies

## 📁 Project Structure

```
todo-app/
├── backend/
│   ├── app.py                 # Main Flask application
│   ├── models.py              # Database models
│   ├── database.py            # Database initialization
│   ├── requirements.txt       # Python dependencies
│   ├── pytest.ini             # Pytest configuration
│   ├── test_endpoints.sh      # API testing script
│   ├── instance/
│   │   └── todos.db          # SQLite database (auto-generated)
│   ├── tests/
│   │   ├── __init__.py
│   │   └── test_api.py       # Comprehensive unit tests
│   └── README.md             # Backend documentation
├── frontend/
│   ├── index.html            # Main HTML page
│   ├── css/
│   │   └── styles.css        # Responsive styling
│   ├── js/
│   │   └── app.js            # Application logic
│   └── README.md             # Frontend documentation
├── TODO_APP_PLAN.md          # Detailed technical plan
└── README.md                 # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Modern web browser

### 1. Clone or Download the Project
```bash
cd /path/to/todo-app
```

### 2. Set Up Backend

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the Flask application
python app.py
```

The backend will start on `http://localhost:5000`

### 3. Set Up Frontend

Open a new terminal:

```bash
# Navigate to frontend directory
cd frontend

# Option 1: Open directly in browser
open index.html

# Option 2: Use Python HTTP server (recommended)
python -m http.server 8000
# Then open http://localhost:8000 in your browser
```

## 📚 API Documentation

### Base URL
```
http://localhost:5000/api
```

### Endpoints

| Method | Endpoint | Description | Request Body |
|--------|----------|-------------|--------------|
| GET | `/todos` | Get all todos | None |
| GET | `/todos/<id>` | Get single todo | None |
| POST | `/todos` | Create new todo | `{title, description?}` |
| PUT | `/todos/<id>` | Update todo | `{title?, description?, completed?}` |
| DELETE | `/todos/<id>` | Delete todo | None |
| GET | `/health` | Health check | None |

### Example API Calls

**Create a todo:**
```bash
curl -X POST http://localhost:5000/api/todos \
  -H "Content-Type: application/json" \
  -d '{"title":"Buy groceries","description":"Milk, eggs, bread"}'
```

**Get all todos:**
```bash
curl http://localhost:5000/api/todos
```

**Update a todo:**
```bash
curl -X PUT http://localhost:5000/api/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"completed":true}'
```

**Delete a todo:**
```bash
curl -X DELETE http://localhost:5000/api/todos/1
```

## 🧪 Testing

### Run Unit Tests

```bash
cd backend

# Run tests with coverage
pytest --cov=. --cov-report=term-missing --cov-report=html

# Run tests verbosely
pytest -v

# Run specific test file
pytest tests/test_api.py -v
```

### Test API Endpoints

```bash
cd backend

# Make sure Flask server is running, then:
./test_endpoints.sh
```

## 🛠️ Technology Stack

### Backend
- **Python 3.13** - Programming language
- **Flask 3.1.0** - Web framework
- **Flask-CORS 5.0.0** - CORS handling
- **Flask-SQLAlchemy 3.1.1** - ORM integration
- **SQLAlchemy 2.0.36** - Database ORM
- **SQLite** - Database
- **pytest 8.3.4** - Testing framework
- **pytest-cov 6.0.0** - Code coverage

### Frontend
- **HTML5** - Structure
- **CSS3** - Styling (Flexbox, Grid, CSS Variables)
- **Vanilla JavaScript (ES6+)** - Logic and interactivity
- **Fetch API** - HTTP requests

## 📱 Features in Detail

### Todo Management
- ➕ Add new todos with title and optional description
- ✏️ Edit existing todos
- ✅ Mark todos as complete/incomplete
- 🗑️ Delete todos with confirmation
- 📋 View all todos in a clean list

### Filtering
- 🔍 Filter by All, Active, or Completed
- 📊 Real-time count updates for each filter

### User Experience
- 🎨 Beautiful gradient design
- 📱 Fully responsive (mobile, tablet, desktop)
- ⚡ Fast and lightweight
- 🔔 Toast notifications for feedback
- 💾 Automatic data persistence
- ⌨️ Keyboard shortcuts (Escape to close modal)

## 🎨 Customization

### Change Colors
Edit `frontend/css/styles.css`:
```css
:root {
    --primary-color: #4f46e5;  /* Change primary color */
    --success-color: #10b981;  /* Change success color */
    --danger-color: #ef4444;   /* Change danger color */
}
```

### Change API URL
Edit `frontend/js/app.js`:
```javascript
const API_BASE_URL = 'http://your-api-url.com/api';
```

## 🐛 Troubleshooting

### Backend Issues

**Port 5000 already in use:**
```python
# In backend/app.py, change the port:
app.run(debug=True, host='0.0.0.0', port=5001)
```

**Database errors:**
```bash
# Delete the database and restart
rm backend/instance/todos.db
python backend/app.py
```

**Import errors:**
```bash
# Make sure virtual environment is activated
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

### Frontend Issues

**"Unable to connect to server":**
- Ensure Flask backend is running on port 5000
- Check browser console for errors
- Verify CORS is enabled in backend

**CORS errors:**
- Make sure Flask-CORS is installed: `pip install Flask-CORS`
- Verify CORS is enabled in `backend/app.py`

**Styling not loading:**
- Clear browser cache (Ctrl+Shift+R or Cmd+Shift+R)
- Check browser DevTools Network tab

## 📖 Documentation

- [Backend Documentation](backend/README.md) - Detailed backend setup and API docs
- [Frontend Documentation](frontend/README.md) - Frontend features and customization
- [Technical Plan](TODO_APP_PLAN.md) - Complete technical specifications

## 🔒 Security Notes

This is a development/learning project. For production use, consider:
- Add user authentication
- Implement rate limiting
- Use environment variables for configuration
- Add input sanitization
- Use HTTPS
- Implement CSRF protection
- Add proper logging

## 🚧 Future Enhancements

- [ ] User authentication and authorization
- [ ] Multiple todo lists/categories
- [ ] Due dates and reminders
- [ ] Priority levels
- [ ] Search functionality
- [ ] Dark mode toggle
- [ ] Drag-and-drop reordering
- [ ] File attachments
- [ ] Real-time collaboration
- [ ] Export/import functionality
- [ ] Mobile app (React Native)

## 📝 License

This project is created for educational purposes and is free to use and modify.

## 👨‍💻 Development

### Project Timeline
1. ✅ Planning and architecture design
2. ✅ Backend API development
3. ✅ Database schema and models
4. ✅ Unit tests with 90%+ coverage
5. ✅ Frontend UI development
6. ✅ API integration
7. ✅ Testing and documentation

### Code Quality
- Clean, well-documented code
- Comprehensive error handling
- Responsive design principles
- RESTful API best practices
- Test-driven development

## 🤝 Contributing

This is a learning project, but suggestions and improvements are welcome!

1. Fork the project
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📧 Support

For issues or questions:
1. Check the documentation in `backend/README.md` and `frontend/README.md`
2. Review the troubleshooting section above
3. Check browser console and server logs for errors

## 🎓 Learning Resources

This project demonstrates:
- RESTful API design
- Flask web framework
- SQLAlchemy ORM
- Database design
- Frontend-backend integration
- Responsive web design
- JavaScript async/await patterns
- Unit testing with pytest
- CORS handling

---

**Built with ❤️ using Flask and Vanilla JavaScript**