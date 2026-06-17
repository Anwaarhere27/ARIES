import { BrowserRouter, Routes, Route } from "react-router-dom";
import Home from "./pages/Home";
import InterviewSetup from "./pages/InterviewSetup";
import LiveInterview from "./pages/LiveInterview";
import FinalReport from "./pages/FinalReport";
import "./styles/global.css";

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/setup" element={<InterviewSetup />} />
        <Route path="/interview/:sessionId" element={<LiveInterview />} />
        <Route path="/report/:sessionId" element={<FinalReport />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;