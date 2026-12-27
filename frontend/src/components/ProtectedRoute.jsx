import { Navigate } from 'react-router-dom'

// Demo only: this hides the page, but does not secure the API
export default function ProtectedRoute({ children }) {
  return localStorage.getItem('user') ? children : <Navigate to="/login" replace />
}