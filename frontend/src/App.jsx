import { useState } from 'react'
import Header from './components/Header'
import SetupForm from './components/SetupForm'
import QuestionCard from './components/QuestionCard'
import FeedbackCard from './components/FeedbackCard'
import ReportCard from './components/ReportCard'

import {
  startSession,
  submitAnswer,
  getReport
} from './services/api'

export default function App() {
  const [sessionId, setSessionId] = useState('')
  const [question, setQuestion] = useState(null)
  const [feedback, setFeedback] = useState(null)
  const [report, setReport] = useState(null)
  const [loading, setLoading] = useState(false)

  const handleStart = async (payload) => {
    try {
      setLoading(true)

      const data = await startSession(payload)

      setSessionId(data.session_id)

      setQuestion({
        question:
          data.first_question ||
          data.question ||
          'Interview Started',

        question_type: data.question_type || 'Technical',
        question_number: data.question_number || 1
      })
    } catch (err) {
      console.error(err)
      alert('Failed to start interview')
    } finally {
      setLoading(false)
    }
  }

  const handleAnswer = async (answer) => {
    try {
      const data = await submitAnswer({
        session_id: sessionId,
        answer
      })

      setFeedback(data)

      if (data.status === 'complete') {
        const reportData = await getReport(sessionId)

        setReport(reportData)
        setQuestion(null)
        return
      }

      setQuestion({
        question: data.next_question,
        question_type: data.question_type || 'Technical',
        question_number: data.question_number || 1
      })
    } catch (err) {
      console.error(err)
      alert('Failed to submit answer')
    }
  }

  return (
    <main className="container">
      <div className="bg-gradient"></div>

      <Header />

      {!sessionId && (
        <div className="fade-up">
          <SetupForm onStart={handleStart} />
        </div>
      )}

      {loading && (
        <div className="card loading-card">
          <div className="loader"></div>
          <p>Generating AI interview...</p>
        </div>
      )}

      {question && (
        <div className="fade-up">
          <QuestionCard
            question={question.question}
            type={question.question_type}
            number={question.question_number}
            onSubmit={handleAnswer}
          />
        </div>
      )}

      {feedback && (
        <div className="fade-up">
          <FeedbackCard data={feedback} />
        </div>
      )}

      {report && (
        <div className="fade-up">
          <ReportCard report={report} />
        </div>
      )}
    </main>
  )
}