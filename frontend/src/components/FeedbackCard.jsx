export default function FeedbackCard({ data }) {
  if (!data) return null

  return (
    <div className="card feedback">
      <h3>AI Feedback</h3>

      <p>{data.feedback}</p>

      <div className="score-grid">
        <div>
          <strong>{data.scores.score_clarity}</strong>
          <span>Clarity</span>
        </div>

        <div>
          <strong>{data.scores.score_depth}</strong>
          <span>Depth</span>
        </div>

        <div>
          <strong>{data.scores.score_relevance}</strong>
          <span>Relevance</span>
        </div>
      </div>
    </div>
  )
}