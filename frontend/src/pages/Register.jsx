import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { App, Button, Card, Form, Input } from 'antd'
import { api, getError } from '../api/client'

export default function Register() {
  const [loading, setLoading] = useState(false)
  const { message } = App.useApp()
  const navigate = useNavigate()

  async function onFinish(values) {
    setLoading(true)
    try {
      await api.post('/auth/register', values)
      message.success('Account created. Please log in.')
      navigate('/login')
    } catch (error) {
      message.error(getError(error))
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-100 p-4">
      <Card title="Register" className="w-full max-w-sm">
        <Form layout="vertical" onFinish={onFinish}>
          <Form.Item name="username" label="Username" rules={[
            { required: true },
            { min: 3, max: 30 },
            { pattern: /^[A-Za-z0-9_]+$/, message: 'Letters, numbers and _ only' },
          ]}>
            <Input />
          </Form.Item>
          <Form.Item name="email" label="Email" rules={[{ required: true }, { type: 'email' }]}>
            <Input />
          </Form.Item>
          <Form.Item name="full_name" label="Full name" rules={[{ max: 100 }]}>
            <Input />
          </Form.Item>
          <Form.Item name="password" label="Password" rules={[
            { required: true },
            { pattern: /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d).{8,}$/,
              message: '8+ characters with uppercase, lowercase and a number' },
          ]}>
            <Input.Password />
          </Form.Item>
          <Button type="primary" htmlType="submit" loading={loading} block>Register</Button>
        </Form>
        <p className="mt-4 text-center">Have an account? <Link to="/login">Login</Link></p>
      </Card>
    </div>
  )
}