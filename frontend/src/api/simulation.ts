/**
 * API client for simulation endpoints.
 * 
 * Type-safe HTTP requests using axios.
 */

import axios, { AxiosError } from 'axios'
import type { SimulationRequest, SimulationResponse, ErrorResponse } from '../types/simulation'

const API_BASE_URL = 'http://127.0.0.1:8000/api/v1'

export const simulationApi = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
})

/**
 * Run DC motor open-loop simulation.
 */
export async function runDCMotorSimulation(
  request: SimulationRequest
): Promise<SimulationResponse> {
  try {
    const response = await simulationApi.post<SimulationResponse | ErrorResponse>(
      '/simulation/dc-motor/open-loop',
      request
    )
    
    const data = response.data
    
    // Check if response indicates failure
    if (!data.success) {
      const errorData = data as ErrorResponse
      throw new Error(errorData.error.message)
    }
    
    return data as SimulationResponse
  } catch (error) {
    if (axios.isAxiosError(error)) {
      const axiosError = error as AxiosError
      if (axiosError.response) {
        // Server responded with error
        const errorData = axiosError.response.data as any
        if (errorData.detail) {
          // FastAPI validation error
          const details = Array.isArray(errorData.detail)
            ? errorData.detail.map((d: any) => d.msg).join(', ')
            : errorData.detail
          throw new Error(`Validation error: ${details}`)
        } else if (errorData.error) {
          // Our error response format
          throw new Error(errorData.error.message)
        }
      } else if (axiosError.request) {
        // Network error - backend not running
        throw new Error('Cannot connect to backend. Make sure the server is running at http://127.0.0.1:8000')
      }
    }
    
    // Re-throw unknown errors
    throw error
  }
}

/**
 * Check backend health.
 */
export async function checkBackendHealth(): Promise<{ status: string; version: string }> {
  try {
    const response = await axios.get('http://127.0.0.1:8000/health', { timeout: 5000 })
    return response.data
  } catch (error) {
    throw new Error('Backend not available')
  }
}
