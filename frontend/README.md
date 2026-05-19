# Todo App - Frontend

Modern, responsive frontend for the Todo application built with vanilla JavaScript, HTML5, and CSS3.

## Features

- ✨ Clean, modern UI with gradient design
- 📱 Fully responsive (mobile, tablet, desktop)
- 🎨 Beautiful animations and transitions
- 🔄 Real-time updates without page refresh
- 🎯 Filter todos by status (All, Active, Completed)
- ✏️ Edit todos with modal dialog
- 🗑️ Delete with confirmation
- ✅ Mark todos as complete/incomplete
- 🔔 Toast notifications for user feedback
- 🚀 Fast and lightweight (no frameworks)

## Project Structure

```
frontend/
├── index.html          # Main HTML file
├── css/
│   └── styles.css      # All styling and responsive design
├── js/
│   └── app.js          # Application logic and API calls
└── assets/             # Images, icons, etc. (optional)
```

## Prerequisites

- A modern web browser (Chrome, Firefox, Safari, Edge)
- Flask backend running on `http://localhost:5000`

## Running the Frontend

### Option 1: Open Directly in Browser
Simply open `index.html` in your web browser:
```bash
open frontend/index.html
```

### Option 2: Use Python HTTP Server (Recommended)
```bash
cd frontend
python -m http.server 8000
```
Then open: `http://localhost:8000`

### Option 3: Use Node.js HTTP Server
```bash
cd frontend
npx http-server -p 8000
```
Then open: `http://localhost:8000`

## Configuration

The API base URL is configured in `js/app.js`:
```javascript
const API_BASE_URL = 'http://localhost:5000/api';
```

If your backend runs on a different port or host, update this constant.

## Usage

### Adding a Todo
1. Enter a title in the "What needs to be done?" field
2. Optionally add a description
3. Click "Add Todo" or press Enter

### Filtering Todos
- Click "All" to see all todos
- Click "Active" to see incomplete todos
- Click "Completed" to see completed todos

### Completing a Todo
- Click the checkbox next to a todo to mark it as complete
- Click again to mark as incomplete

### Editing a Todo
1. Click the "Edit" button on a todo
2. Modify the title and/or description in the modal
3. Click "Save Changes"

### Deleting a Todo
1. Click the "Delete" button on a todo
2. Confirm the deletion in the dialog

## Features Breakdown

### Responsive Design
- **Desktop**: Full-width layout with side-by-side buttons
- **Tablet**: Adjusted spacing and button sizes
- **Mobile**: Stacked layout with full-width buttons

### Keyboard Shortcuts
- **Escape**: Close edit modal
- **Enter**: Submit forms

### Visual Feedback
- Loading spinner while fetching data
- Toast notifications for actions
- Error messages for failures
- Empty state when no todos exist
- Smooth animations and transitions

### Error Handling
- Connection errors (backend not running)
- API errors (validation, server errors)
- User-friendly error messages
- Automatic error dismissal

## Browser Compatibility

Tested and working on:
- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## Customization

### Colors
Edit CSS variables in `css/styles.css`:
```css
:root {
    --primary-color: #4f46e5;
    --success-color: #10b981;
    --danger-color: #ef4444;
    /* ... more colors */
}
```

### API Endpoint
Edit in `js/app.js`:
```javascript
const API_BASE_URL = 'http://your-api-url.com/api';
```

## Performance

- No external dependencies
- Minimal JavaScript (~485 lines)
- Optimized CSS (~682 lines)
- Fast load times
- Efficient DOM updates

## Accessibility

- Semantic HTML5 elements
- Proper form labels
- Keyboard navigation support
- Focus management
- ARIA attributes where needed

## Development

### File Organization
- `index.html`: Structure and content
- `css/styles.css`: All styling (organized by sections)
- `js/app.js`: All JavaScript (organized by functionality)

### Code Structure
JavaScript is organized into sections:
1. Configuration
2. State Management
3. API Functions
4. UI Rendering
5. Event Handlers
6. Helper Functions
7. Initialization

## Troubleshooting

### "Unable to connect to the server"
- Make sure the Flask backend is running on port 5000
- Check the API_BASE_URL in `js/app.js`
- Check browser console for CORS errors

### Todos not loading
- Open browser DevTools (F12)
- Check Console for errors
- Check Network tab for failed requests
- Verify backend is running: `curl http://localhost:5000/api/health`

### CORS Errors
- Ensure Flask-CORS is installed in backend
- Verify CORS is enabled in `backend/app.py`

### Styling Issues
- Clear browser cache (Ctrl+Shift+R or Cmd+Shift+R)
- Check if `styles.css` is loading in DevTools Network tab

## Future Enhancements

Potential features to add:
- [ ] Dark mode toggle
- [ ] Drag and drop reordering
- [ ] Due dates and reminders
- [ ] Categories/tags
- [ ] Search functionality
- [ ] Bulk actions (delete all completed)
- [ ] Export/import todos
- [ ] Offline support with Service Workers
- [ ] User authentication
- [ ] Real-time sync with WebSockets

## License

This project is part of a learning exercise and is free to use and modify.