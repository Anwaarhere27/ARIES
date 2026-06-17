import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { setupInterviewWithFiles } from "../services/api";

function InterviewSetup() {
  const navigate = useNavigate();

  const [form, setForm] = useState({
    candidate_name: "",
    role_title: "",
    experience_level: "mid-level",
    interview_type: "technical",
  });

  const [resumeFile, setResumeFile] = useState(null);
  const [jobFile, setJobFile] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleChange = (e) => {
    setForm({
      ...form,
      [e.target.name]: e.target.value,
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!resumeFile || !jobFile) {
      alert("Please upload both resume and job description files.");
      return;
    }

    const formData = new FormData();
    formData.append("candidate_name", form.candidate_name);
    formData.append("role_title", form.role_title);
    formData.append("experience_level", form.experience_level);
    formData.append("interview_type", form.interview_type);
    formData.append("resume_file", resumeFile);
    formData.append("job_description_file", jobFile);

    setLoading(true);

    try {
      const data = await setupInterviewWithFiles(formData);
      navigate(`/interview/${data.session_id}`);
    } catch (error) {
      alert(error.response?.data?.detail || "Failed to create interview session");
      console.error(error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="page">
      <div className="card wide">
        <h2>Interview Setup</h2>

        <form onSubmit={handleSubmit} className="form">
          <input
            name="candidate_name"
            placeholder="Candidate Name"
            value={form.candidate_name}
            onChange={handleChange}
            required
          />

          <input
            name="role_title"
            placeholder="Role Title"
            value={form.role_title}
            onChange={handleChange}
            required
          />

          <select
            name="experience_level"
            value={form.experience_level}
            onChange={handleChange}
          >
            <option value="junior">Junior</option>
            <option value="mid-level">Mid-level</option>
            <option value="senior">Senior</option>
          </select>

          <select
            name="interview_type"
            value={form.interview_type}
            onChange={handleChange}
          >
            <option value="technical">Technical</option>
            <option value="system-design">System Design</option>
            <option value="behavioral">Behavioral</option>
          </select>

          <div className="upload-section">
  <label className="upload-label">Resume</label>

  <label className="upload-box">
    <input
      type="file"
      accept=".pdf,.docx,.txt"
      onChange={(e) => setResumeFile(e.target.files[0])}
      hidden
      required
    />

    <div className="upload-content">
      <h4>📄 Upload Resume</h4>
      <p>
        {resumeFile
          ? resumeFile.name
          : "PDF, DOCX or TXT"}
      </p>
    </div>
  </label>
</div>

<div className="upload-section">
  <label className="upload-label">Job Description</label>

  <label className="upload-box">
    <input
      type="file"
      accept=".pdf,.docx,.txt"
      onChange={(e) => setJobFile(e.target.files[0])}
      hidden
      required
    />

    <div className="upload-content">
      <h4>📋 Upload Job Description</h4>
      <p>
        {jobFile
          ? jobFile.name
          : "PDF, DOCX or TXT"}
      </p>
    </div>
  </label>
</div>

          <button disabled={loading}>
            {loading ? "Creating..." : "Start Interview"}
          </button>
        </form>
      </div>
    </div>
  );
}

export default InterviewSetup;