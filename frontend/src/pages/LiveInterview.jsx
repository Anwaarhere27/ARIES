import { useEffect, useRef, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";
import { createInterviewSocket } from "../services/websocket";
import { transcribeAudio } from "../services/api";

function LiveInterview() {
  const { sessionId } = useParams();
  const navigate = useNavigate();

    const socketRef = useRef(null);
    const mediaRecorderRef = useRef(null);
    const audioChunksRef = useRef([]);
    const selectedVoiceRef = useRef(null);

  const [messages, setMessages] = useState([]);
  const [answer, setAnswer] = useState("");
  const [evaluation, setEvaluation] = useState(null);
  const [stage, setStage] = useState("");
  const [difficulty, setDifficulty] = useState("");
  const [loading, setLoading] = useState(true);
  const [waitingForResponse, setWaitingForResponse] = useState(false);
  const [isRecording, setIsRecording] = useState(false);
  const [isTranscribing, setIsTranscribing] = useState(false);

  useEffect(() => {
    const socket = createInterviewSocket(sessionId);
    socketRef.current = socket;

    socket.onopen = () => {
      console.log("WebSocket connected");
    };

    socket.onmessage = (event) => {
      const data = JSON.parse(event.data);
      setLoading(false);
      setWaitingForResponse(false);

      if (data.type === "question") {
        setMessages((prev) => [
          ...prev,
          {
            role: "interviewer",
            content: data.question,
          },
        ]);

        speakText(data.question);

        setEvaluation(data.latest_evaluation || null);
        setStage(data.interview_stage);
        setDifficulty(data.difficulty_level);
      }

      if (data.type === "completed") {
        localStorage.setItem(
          `report_${sessionId}`,
          JSON.stringify(data.final_report)
        );

        navigate(`/report/${sessionId}`);
      }

      if (data.type === "error") {
        alert(data.message);
      }
    };

    socket.onerror = (error) => {
      console.error("WebSocket error", error);
      setLoading(false);
      setWaitingForResponse(false);
    };

    socket.onclose = () => {
      console.log("WebSocket closed");
    };

    return () => {
      window.speechSynthesis.cancel();

      if (
        socket.readyState === WebSocket.OPEN ||
        socket.readyState === WebSocket.CONNECTING
      ) {
        socket.close();
      }
    };
  }, [sessionId, navigate]);

  useEffect(() => {
  const loadVoices = () => {
    const voices = window.speechSynthesis.getVoices();

    selectedVoiceRef.current =
      voices.find((v) =>
        v.name.includes("Microsoft Zira")
      ) || voices[0];

    console.log(
      "Selected Voice:",
      selectedVoiceRef.current?.name
    );
  };

  loadVoices();

  window.speechSynthesis.onvoiceschanged = loadVoices;

  return () => {
    window.speechSynthesis.onvoiceschanged = null;
  };
}, []);

  const speakText = (text) => {
  if (!window.speechSynthesis) return;

  window.speechSynthesis.cancel();

  const voices = window.speechSynthesis.getVoices();

  const ziraVoice =
    voices.find((voice) =>
      voice.name.includes("Microsoft Zira")
    );

  const utterance = new SpeechSynthesisUtterance(text);

  if (ziraVoice) {
    utterance.voice = ziraVoice;
  }

  utterance.lang = "en-US";

  // Zira sounds best around these settings
  utterance.rate = 0.95;
  utterance.pitch = 1.0;
  utterance.volume = 1.0;

  window.speechSynthesis.speak(utterance);
};

  const replayQuestion = () => {
    const lastQuestion = [...messages]
      .reverse()
      .find((msg) => msg.role === "interviewer");

    if (lastQuestion) {
      speakText(lastQuestion.content);
    }
  };

  const startRecording = async () => {
    try {
      window.speechSynthesis.cancel();
      setAnswer("");
      audioChunksRef.current = [];

      const stream = await navigator.mediaDevices.getUserMedia({
        audio: true,
      });

      const mediaRecorder = new MediaRecorder(stream, {
        mimeType: "audio/webm",
      });

      mediaRecorderRef.current = mediaRecorder;

      mediaRecorder.ondataavailable = (event) => {
        if (event.data.size > 0) {
          audioChunksRef.current.push(event.data);
        }
      };

      mediaRecorder.onstop = async () => {
        setIsRecording(false);
        setIsTranscribing(true);

        const audioBlob = new Blob(audioChunksRef.current, {
          type: "audio/webm",
        });

        stream.getTracks().forEach((track) => track.stop());

        try {
          const result = await transcribeAudio(audioBlob);
          setAnswer(result.transcript || "");
        } catch (error) {
          console.error("Transcription error:", error);
          alert("Failed to transcribe audio.");
        } finally {
          setIsTranscribing(false);
        }
      };

      mediaRecorder.start();
      setIsRecording(true);
    } catch (error) {
      console.error("Microphone error:", error);
      alert("Microphone permission denied or unavailable.");
    }
  };

  const stopRecording = () => {
    if (
      mediaRecorderRef.current &&
      mediaRecorderRef.current.state !== "inactive"
    ) {
      mediaRecorderRef.current.stop();
    }
  };

  const sendAnswer = () => {
    if (!answer.trim()) return;

    if (!socketRef.current || socketRef.current.readyState !== WebSocket.OPEN) {
      alert("WebSocket is not connected yet.");
      return;
    }

    window.speechSynthesis.cancel();

    setMessages((prev) => [
      ...prev,
      {
        role: "candidate",
        content: answer,
      },
    ]);

    socketRef.current.send(
      JSON.stringify({
        type: "answer",
        answer,
      })
    );

    setAnswer("");
    setWaitingForResponse(true);
  };

  return (
    <div className="interview-layout">
      <div className="chat-section">
        <div className="top-bar">
          <h2>Live Voice Interview</h2>
          <span>Stage: {stage || "Starting"}</span>
          <span>Difficulty: {difficulty || "Easy"}</span>
        </div>

        <div className="chat-window">
          {loading && <p>Starting interview...</p>}

          {messages.map((msg, index) => (
            <div key={index} className={`message ${msg.role}`}>
              <strong>
                {msg.role === "interviewer" ? "AI Interviewer" : "You"}
              </strong>
              <p>{msg.content}</p>
            </div>
          ))}

          {waitingForResponse && <p>AI is thinking...</p>}
        </div>

        <div className="voice-controls">
          <button type="button" onClick={replayQuestion}>
            🔊 Replay Question
          </button>

          {!isRecording ? (
            <button
              type="button"
              onClick={startRecording}
              disabled={isTranscribing || waitingForResponse}
            >
              🎙️ Start Recording
            </button>
          ) : (
            <button type="button" onClick={stopRecording}>
              ⏹ Stop Recording
            </button>
          )}

          <span className={isRecording ? "listening active" : "listening"}>
            {isRecording
              ? "Recording..."
              : isTranscribing
              ? "Transcribing..."
              : "Voice Ready"}
          </span>
        </div>

        <div className="answer-box">
          <textarea
            placeholder="Your transcribed answer will appear here. You can edit before sending..."
            value={answer}
            onChange={(e) => setAnswer(e.target.value)}
            disabled={waitingForResponse || isTranscribing}
          />

          <button
            onClick={sendAnswer}
            disabled={waitingForResponse || isTranscribing || !answer.trim()}
          >
            {waitingForResponse
              ? "Waiting..."
              : isTranscribing
              ? "Transcribing..."
              : "Send Answer"}
          </button>
        </div>
      </div>

      <div className="evaluator-panel">
        <h3>Evaluator Feedback</h3>

        {!evaluation && <p>No evaluation yet.</p>}

        {evaluation && (
          <>
            <div className="score">{evaluation.score}/10</div>
            <p>{evaluation.summary}</p>

            <h4>Strengths</h4>
            <ul>
              {evaluation.strengths?.map((item, index) => (
                <li key={index}>{item}</li>
              ))}
            </ul>

            <h4>Weaknesses</h4>
            <ul>
              {evaluation.weaknesses?.map((item, index) => (
                <li key={index}>{item}</li>
              ))}
            </ul>

            <h4>Next Guidance</h4>
            <p>{evaluation.next_question_guidance}</p>
          </>
        )}
      </div>
    </div>
  );
}

export default LiveInterview;