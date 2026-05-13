import axios from 'axios'

const API = axios.create({
  baseURL: 'http://localhost:8000/session'
})

export const startSession = async (payload) => {
  const res = await API.post('/start', payload)
  return res.data
}

export const submitAnswer = async (payload) => {
  const res = await API.post('/answer', payload)
  return res.data
}

export const getReport = async (sessionId) => {
  const res = await API.get(`/report/${sessionId}`)
  return res.data
}