import axios from 'axios'

// Use absolute URL to ensure connection works in all modes
// (file:// protocol, http://, and pywebview)
const API_BASE = 'http://127.0.0.1:5174/api'

const client = axios.create({
  baseURL: API_BASE,
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
})

export async function sendMessage(message) {
  const response = await client.post('/chat', { message })
  return response.data
}

export async function getHistory() {
  const response = await client.get('/history')
  return response.data.history
}

export async function clearHistory() {
  const response = await client.delete('/history')
  return response.data
}

export async function getCategories() {
  const response = await client.get('/knowledge/categories')
  return response.data
}

export async function getUniversityTips() {
  const response = await client.get('/knowledge/university')
  return response.data
}

export async function getTradingInfo() {
  const response = await client.get('/knowledge/trading')
  return response.data
}

export async function healthCheck() {
  const response = await client.get('/health')
  return response.data
}
