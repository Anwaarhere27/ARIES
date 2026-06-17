import { useNavigate } from "react-router-dom";

function Home() {
  const navigate = useNavigate();

  return (
    <div className="page center">
      <div className="card hero">
        <h1>ARIES</h1>
        <p>Automated Candidate Interview & Evaluation System</p>
        <button onClick={() => navigate("/setup")}>Start Interview</button>
      </div>
    </div>
  );
}

export default Home;