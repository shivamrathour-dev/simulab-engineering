/**
 * API client for simulation endpoints.
 * 
 * Type-safe HTTP requests using axios.
 */

import axios from 'axios'

const API_BASE_URL = 'http://127.0.0.1:8000/api/v1'

export const simulationApi = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
})

// API methods will be implemented in Phase 1
