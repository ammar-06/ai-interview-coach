import { useState } from 'react'

export default function QuestionCard({
  question,
  type,
  number,
  onSubmit
}) {
  const [answer, setAnswer] = useState('')

  const submit = () => {
    if (!answer.trim()) return

    onSubmit(answer)
    setAnswer('')
  }

  return (
    <div className="card">
      <div className="question-top">
        <span className="badge">{type}</span>
        <span>Question {number}</span>
      </div>

      <h2>{question}</h2>

      <textarea
        rows="8"
        placeholder="Type your answer..."
        value={answer}
        onChange={(e) => setAnswer(e.target.value)}
      />

      <button onClick={submit}>Submit Answer</button>
    </div>
  )
}