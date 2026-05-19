/**
 * Todo App - Frontend JavaScript
 * Handles all UI interactions and API communication
 */

// API Configuration
const API_BASE_URL = 'http://localhost:5000/api';

// State Management
let todos = [];
let currentFilter = 'all';
let editingTodoId = null;

// DOM Elements
const elements = {
    addTodoForm: document.getElementById('add-todo-form'),
    todoTitle: document.getElementById('todo-title'),
    todoDescription: document.getElementById('todo-description'),
    todoList: document.getElementById('todo-list'),
    filterButtons: document.querySelectorAll('.filter-btn'),
    loading: document.getElementById('loading'),
    errorMessage: document.getElementById('error-message'),
    emptyState: document.getElementById('empty-state'),
    editModal: document.getElementById('edit-modal'),
    editForm: document.getElementById('edit-todo-form'),
    editTitle: document.getElementById('edit-title'),
    editDescription: document.getElementById('edit-description'),
    modalClose: document.getElementById('modal-close'),
    cancelEdit: document.getElementById('cancel-edit'),
    toast: document.getElementById('toast'),
    countAll: document.getElementById('count-all'),
    countActive: document.getElementById('count-active'),
    countCompleted: document.getElementById('count-completed')
};

// ===================================
// API Functions
// ===================================

/**
 * Fetch all todos from the API
 */
async function fetchTodos() {
    try {
        showLoading(true);
        hideError();
        
        const response = await fetch(`${API_BASE_URL}/todos`);
        const data = await response.json();
        
        if (data.success) {
            todos = data.data;
            renderTodos();
            updateCounts();
        } else {
            showError('Failed to load todos');
        }
    } catch (error) {
        console.error('Error fetching todos:', error);
        showError('Unable to connect to the server. Please make sure the backend is running.');
    } finally {
        showLoading(false);
    }
}

/**
 * Create a new todo
 */
async function createTodo(title, description) {
    try {
        const response = await fetch(`${API_BASE_URL}/todos`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ title, description })
        });
        
        const data = await response.json();
        
        if (data.success) {
            todos.unshift(data.data);
            renderTodos();
            updateCounts();
            showToast('Todo added successfully!', 'success');
            return true;
        } else {
            showError(data.error || 'Failed to create todo');
            return false;
        }
    } catch (error) {
        console.error('Error creating todo:', error);
        showError('Failed to create todo');
        return false;
    }
}

/**
 * Update a todo
 */
async function updateTodo(id, updates) {
    try {
        const response = await fetch(`${API_BASE_URL}/todos/${id}`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(updates)
        });
        
        const data = await response.json();
        
        if (data.success) {
            const index = todos.findIndex(t => t.id === id);
            if (index !== -1) {
                todos[index] = data.data;
            }
            renderTodos();
            updateCounts();
            return true;
        } else {
            showError(data.error || 'Failed to update todo');
            return false;
        }
    } catch (error) {
        console.error('Error updating todo:', error);
        showError('Failed to update todo');
        return false;
    }
}

/**
 * Delete a todo
 */
async function deleteTodo(id) {
    try {
        const response = await fetch(`${API_BASE_URL}/todos/${id}`, {
            method: 'DELETE'
        });
        
        const data = await response.json();
        
        if (data.success) {
            todos = todos.filter(t => t.id !== id);
            renderTodos();
            updateCounts();
            showToast('Todo deleted successfully!', 'success');
            return true;
        } else {
            showError(data.error || 'Failed to delete todo');
            return false;
        }
    } catch (error) {
        console.error('Error deleting todo:', error);
        showError('Failed to delete todo');
        return false;
    }
}

// ===================================
// UI Rendering Functions
// ===================================

/**
 * Render all todos based on current filter
 */
function renderTodos() {
    const filteredTodos = getFilteredTodos();
    
    if (filteredTodos.length === 0) {
        elements.todoList.innerHTML = '';
        elements.emptyState.classList.remove('hidden');
        return;
    }
    
    elements.emptyState.classList.add('hidden');
    
    elements.todoList.innerHTML = filteredTodos.map(todo => `
        <li class="todo-item ${todo.completed ? 'completed' : ''}" data-id="${todo.id}">
            <div class="todo-header">
                <input 
                    type="checkbox" 
                    class="todo-checkbox" 
                    ${todo.completed ? 'checked' : ''}
                    onchange="toggleTodoComplete(${todo.id})"
                >
                <div class="todo-content">
                    <h3 class="todo-title">${escapeHtml(todo.title)}</h3>
                    ${todo.description ? `<p class="todo-description">${escapeHtml(todo.description)}</p>` : ''}
                    <div class="todo-meta">
                        <span class="todo-date">
                            📅 ${formatDate(todo.created_at)}
                        </span>
                    </div>
                </div>
            </div>
            <div class="todo-actions">
                <button class="btn btn-success" onclick="openEditModal(${todo.id})">
                    ✏️ Edit
                </button>
                <button class="btn btn-danger" onclick="confirmDelete(${todo.id})">
                    🗑️ Delete
                </button>
            </div>
        </li>
    `).join('');
}

/**
 * Get filtered todos based on current filter
 */
function getFilteredTodos() {
    switch (currentFilter) {
        case 'active':
            return todos.filter(t => !t.completed);
        case 'completed':
            return todos.filter(t => t.completed);
        default:
            return todos;
    }
}

/**
 * Update todo counts in filter buttons
 */
function updateCounts() {
    const activeCount = todos.filter(t => !t.completed).length;
    const completedCount = todos.filter(t => t.completed).length;
    
    elements.countAll.textContent = todos.length;
    elements.countActive.textContent = activeCount;
    elements.countCompleted.textContent = completedCount;
}

// ===================================
// Event Handlers
// ===================================

/**
 * Handle add todo form submission
 */
elements.addTodoForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const title = elements.todoTitle.value.trim();
    const description = elements.todoDescription.value.trim();
    
    if (!title) {
        showToast('Please enter a title', 'error');
        return;
    }
    
    const success = await createTodo(title, description);
    
    if (success) {
        elements.todoTitle.value = '';
        elements.todoDescription.value = '';
        elements.todoTitle.focus();
    }
});

/**
 * Handle filter button clicks
 */
elements.filterButtons.forEach(button => {
    button.addEventListener('click', () => {
        // Update active state
        elements.filterButtons.forEach(btn => btn.classList.remove('active'));
        button.classList.add('active');
        
        // Update filter and re-render
        currentFilter = button.dataset.filter;
        renderTodos();
    });
});

/**
 * Toggle todo completion status
 */
async function toggleTodoComplete(id) {
    const todo = todos.find(t => t.id === id);
    if (!todo) return;
    
    const success = await updateTodo(id, { completed: !todo.completed });
    
    if (success) {
        showToast(
            todo.completed ? 'Todo marked as incomplete' : 'Todo completed! 🎉',
            'success'
        );
    }
}

/**
 * Open edit modal
 */
function openEditModal(id) {
    const todo = todos.find(t => t.id === id);
    if (!todo) return;
    
    editingTodoId = id;
    elements.editTitle.value = todo.title;
    elements.editDescription.value = todo.description || '';
    elements.editModal.classList.remove('hidden');
    elements.editTitle.focus();
}

/**
 * Close edit modal
 */
function closeEditModal() {
    editingTodoId = null;
    elements.editModal.classList.add('hidden');
    elements.editForm.reset();
}

/**
 * Handle edit form submission
 */
elements.editForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    if (!editingTodoId) return;
    
    const title = elements.editTitle.value.trim();
    const description = elements.editDescription.value.trim();
    
    if (!title) {
        showToast('Please enter a title', 'error');
        return;
    }
    
    const success = await updateTodo(editingTodoId, { title, description });
    
    if (success) {
        showToast('Todo updated successfully!', 'success');
        closeEditModal();
    }
});

/**
 * Modal close handlers
 */
elements.modalClose.addEventListener('click', closeEditModal);
elements.cancelEdit.addEventListener('click', closeEditModal);

// Close modal when clicking outside
elements.editModal.addEventListener('click', (e) => {
    if (e.target === elements.editModal) {
        closeEditModal();
    }
});

// Close modal with Escape key
document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && !elements.editModal.classList.contains('hidden')) {
        closeEditModal();
    }
});

/**
 * Confirm and delete todo
 */
async function confirmDelete(id) {
    const todo = todos.find(t => t.id === id);
    if (!todo) return;
    
    const confirmed = confirm(`Are you sure you want to delete "${todo.title}"?`);
    
    if (confirmed) {
        await deleteTodo(id);
    }
}

// ===================================
// UI Helper Functions
// ===================================

/**
 * Show/hide loading spinner
 */
function showLoading(show) {
    if (show) {
        elements.loading.classList.remove('hidden');
        elements.todoList.classList.add('hidden');
    } else {
        elements.loading.classList.add('hidden');
        elements.todoList.classList.remove('hidden');
    }
}

/**
 * Show error message
 */
function showError(message) {
    elements.errorMessage.textContent = message;
    elements.errorMessage.classList.remove('hidden');
    
    // Auto-hide after 5 seconds
    setTimeout(() => {
        hideError();
    }, 5000);
}

/**
 * Hide error message
 */
function hideError() {
    elements.errorMessage.classList.add('hidden');
}

/**
 * Show toast notification
 */
function showToast(message, type = 'success') {
    elements.toast.textContent = message;
    elements.toast.className = `toast ${type}`;
    elements.toast.classList.remove('hidden');
    
    // Auto-hide after 3 seconds
    setTimeout(() => {
        elements.toast.classList.add('hidden');
    }, 3000);
}

/**
 * Format date for display
 */
function formatDate(dateString) {
    const date = new Date(dateString);
    const now = new Date();
    const diffMs = now - date;
    const diffMins = Math.floor(diffMs / 60000);
    const diffHours = Math.floor(diffMs / 3600000);
    const diffDays = Math.floor(diffMs / 86400000);
    
    if (diffMins < 1) return 'Just now';
    if (diffMins < 60) return `${diffMins} minute${diffMins > 1 ? 's' : ''} ago`;
    if (diffHours < 24) return `${diffHours} hour${diffHours > 1 ? 's' : ''} ago`;
    if (diffDays < 7) return `${diffDays} day${diffDays > 1 ? 's' : ''} ago`;
    
    return date.toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric'
    });
}

/**
 * Escape HTML to prevent XSS
 */
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// ===================================
// Initialization
// ===================================

/**
 * Initialize the app
 */
function init() {
    console.log('🚀 Todo App initialized');
    console.log('📡 API Base URL:', API_BASE_URL);
    
    // Load todos on startup
    fetchTodos();
    
    // Focus on title input
    elements.todoTitle.focus();
}

// Start the app when DOM is ready
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
} else {
    init();
}

// Make functions available globally for inline event handlers
window.toggleTodoComplete = toggleTodoComplete;
window.openEditModal = openEditModal;
window.confirmDelete = confirmDelete;

// Made with Bob
