import axios from "axios";

const API_BASE_URL = "http://127.0.0.1:8000";

export const setupInterview = async (payload) => {
  const response = await axios.post(`${API_BASE_URL}/interview/setup`, payload);
  return response.data;
};

export const getInterview = async (sessionId) => {
  const response = await axios.get(`${API_BASE_URL}/interview/${sessionId}`);
  return response.data;
};

export const setupInterviewWithFiles = async (formData) => {
  const response = await axios.post(
    `${API_BASE_URL}/interview/setup/upload`,
    formData,
    {
      headers: {
        "Content-Type": "multipart/form-data",
      },
    }
  );

  return response.data;
};


export const transcribeAudio = async (audioBlob) => {
  const formData = new FormData();
  formData.append("audio", audioBlob, "answer.webm");

  const response = await axios.post(
    `${API_BASE_URL}/voice/transcribe`,
    formData,
    {
      headers: {
        "Content-Type": "multipart/form-data",
      },
    }
  );

  return response.data;
};