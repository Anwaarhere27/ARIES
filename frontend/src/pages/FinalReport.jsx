import { useParams, useNavigate } from "react-router-dom";

function FinalReport() {
  const { sessionId } = useParams();
  const navigate = useNavigate();

  const report = JSON.parse(localStorage.getItem(`report_${sessionId}`));

  if (!report) {
    return (
      <div className="page center">
        <div className="card">
          <h2>No report found</h2>
          <button onClick={() => navigate("/")}>Go Home</button>
        </div>
      </div>
    );
  }

  return (
    <div className="page">
      <div className="card wide">
        <h2>Final Interview Report</h2>

        <h3>{report.candidate_name}</h3>
        <p>{report.role_title}</p>

        <div className="report-score">
          {report.overall_score}/10
        </div>

        <h3>Recommendation</h3>
        <p>{report.recommendation}</p>

        <h3>Summary</h3>
        <p>{report.summary}</p>

        <h3>Strengths</h3>
        <ul>
          {report.strengths?.map((item, index) => (
            <li key={index}>{item}</li>
          ))}
        </ul>

        <h3>Weaknesses</h3>
        <ul>
          {report.weaknesses?.map((item, index) => (
            <li key={index}>{item}</li>
          ))}
        </ul>

        <h3>Recommended Next Round</h3>
        <p>{report.recommended_next_round}</p>

        <button onClick={() => navigate("/")}>Start New Interview</button>
      </div>
    </div>
  );
}

export default FinalReport;