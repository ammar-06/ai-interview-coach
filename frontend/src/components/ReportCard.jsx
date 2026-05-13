export default function ReportCard({ report }) {
  return (
    <div className="card report">
      <h2>Interview Report</h2>

      <div className="report-item">
        <span>Overall Score</span>
        <strong>{report.overall_score}</strong>
      </div>

      <div className="report-item">
        <span>Strongest Area</span>
        <strong>{report.strongest_area}</strong>
      </div>

      <div className="report-item">
        <span>Biggest Weakness</span>
        <strong>{report.biggest_weakness}</strong>
      </div>

      <div>
        <h3>Top Improvements</h3>

        <ul>
          {report.top_3_improvements.map((item, i) => (
            <li key={i}>{item}</li>
          ))}
        </ul>
      </div>
    </div>
  )
}