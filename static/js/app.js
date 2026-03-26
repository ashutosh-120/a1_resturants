// Vanilla JavaScript Engine for Auth and State Management

// Constants
const API_URL = '/api';

// State
let currentUser = JSON.parse(localStorage.getItem('food_sys_user')) || null;
let currentToken = localStorage.getItem('food_sys_token') || null;

// DOM Load Init
document.addEventListener('DOMContentLoaded', () => {
  renderAuthNav();
});

// Update Navigation based on Auth
function renderAuthNav() {
  const authLinks = document.getElementById('auth-links');
  if (!authLinks) return;

  if (currentUser && currentToken) {
    let dashLink = '';
    if (currentUser.role === 'Customer') dashLink = '<a href="/">Home</a><a href="/checkout">Cart</a>';
    if (currentUser.role === 'RestaurantOwner') dashLink = '<a href="/restaurant/dashboard">Dashboard</a>';
    if (currentUser.role === 'Driver') dashLink = '<a href="/driver/dashboard">Dashboard</a>';
    if (currentUser.role === 'Admin') dashLink = '<a href="/admin/dashboard">Admin Panel</a>';
    
    authLinks.innerHTML = `
      ${dashLink}
      <a href="#" onclick="logout(event)" style="color: var(--text-secondary);">Logout (${currentUser.role})</a>
    `;
  } else {
    authLinks.innerHTML = `
      <a href="/">Menu</a>
      <a href="/login" class="btn-primary" style="padding: 0.5rem 1rem;">Sign In</a>
    `;
  }
}

// Global Logout
function logout(e) {
  if(e) e.preventDefault();
  localStorage.removeItem('food_sys_token');
  localStorage.removeItem('food_sys_user');
  currentUser = null;
  currentToken = null;
  window.location.href = '/login';
}

// Fetch wrapper with Auth
async function apiFetch(endpoint, options = {}) {
  const headers = { 'Content-Type': 'application/json' };
  if (currentToken) {
    headers['Authorization'] = `Bearer ${currentToken}`;
  }
  
  const response = await fetch(`${API_URL}${endpoint}`, {
    ...options,
    headers: { ...headers, ...options.headers }
  });
  
  return response;
}
