import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add token to requests automatically
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Auth APIs
export const authAPI = {
  register: (data) => api.post('/auth/register', data),
  login: (data) => api.post('/auth/login', data),
  getCurrentUser: () => api.get('/auth/me'),
};

// Project APIs
export const projectAPI = {
  create: (data) => api.post('/projects/', data),
  getAll: () => api.get('/projects/'),
  getById: (id) => api.get(`/projects/${id}`),
  update: (id, data) => api.put(`/projects/${id}`, data),
  delete: (id) => api.delete(`/projects/${id}`),
};

// Document APIs
export const documentAPI = {
  generateSectionContent: (section_id) => 
    api.post('/documents/generate-section-content', { section_id }),
  
  generateAllContent: (project_id) => 
    api.post(`/documents/generate-all-content/${project_id}`),
  
  refineSectionContent: (section_id, prompt) => 
    api.post('/documents/refine-section-content', { section_id, prompt }),
  
  addFeedback: (section_id, feedback_type, comment = null) => 
    api.post('/documents/feedback', { section_id, feedback_type, comment }),
  exportDocument: (project_id) => 
    api.get(`/documents/export/${project_id}`, { responseType: 'blob' }),
};

export default api;