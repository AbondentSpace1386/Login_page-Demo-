import axios from 'axios'

export const api = axios.create({ baseURL: 'http://127.0.0.1:8000' })

// Turn FastAPI errors into one readable message
export function getError(error) {
  const detail = error.response?.data?.detail
  if (Array.isArray(detail)) return detail.map((d) => d.msg).join(', ') // 422
  return detail || 'Cannot reach the server'
}