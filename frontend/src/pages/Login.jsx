import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { App, Button, Card, Form, Input } from 'antd'
import { api, getError } from '../api/client'

export default function Login() {
  const [loading, setLoading] = useState(false)
  const { message } = App.useApp()
  const navigate = useNavigate()

  async function onFinish(values) {
    setLoading(true)
    try {
      const { data } = await api.post('/auth/login', values)
      localStorage.setItem('user', JSON.stringify(data))
      message.success(`Welcome, ${data.username}`)
      navigate('/dashboard')
    } catch (error) {
      message.error(getError(error))
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-100 p-4">
      <Card title="Login" className="w-full max-w-sm">
        <Form layout="vertical" onFinish={onFinish}>
          <Form.Item name="username" label="Username" rules={[{ required: true }]}>
            <Input />
          </Form.Item>
          <Form.Item name="password" label="Password" rules={[{ required: true }]}>
            <Input.Password />
          </Form.Item>
          <Button type="primary" htmlType="submit" loading={loading} block>Login</Button>
        </Form>
        <p className="mt-4 text-center">New here? <Link to="/register">Register</Link></p>
      </Card>
    </div>
  )
}