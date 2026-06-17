# ARIES - Automated Recruitment Interview Evaluation System

## Overview

ARIES (Automated Recruitment Interview Evaluation System) is an AI-powered interview platform that conducts technical interviews, evaluates candidate responses in real time, and generates hiring recommendations.

Unlike traditional Applicant Tracking Systems (ATS) that rely on keyword matching, ARIES functions as an autonomous recruitment agent capable of:

* Understanding resumes and job descriptions
* Generating dynamic interview questions
* Conducting voice-based technical interviews
* Evaluating responses in real time
* Producing comprehensive hiring reports
* Adapting question difficulty based on candidate performance

The system leverages LangGraph, FastAPI, React, WebSockets, Groq LLMs, and Faster-Whisper to create a realistic AI interviewer experience.

---

# Features

## Dynamic Interview Generation

Questions are generated dynamically using:

* Candidate Resume
* Job Description
* Previous Answers
* Interview Progress

No hardcoded question bank is used.

---

## Multi-Agent Architecture

ARIES uses multiple AI agents:

### AI Interviewer Agent

Responsible for:

* Generating questions
* Asking follow-up questions
* Adapting interview flow
* Increasing or decreasing difficulty

### AI Evaluator Agent

Responsible for:

* Technical scoring
* Communication scoring
* Confidence scoring
* Job-fit analysis
* Real-time feedback

### AI Report Agent

Responsible for:

* Final report generation
* Hiring recommendations
* Candidate strengths analysis
* Candidate weaknesses analysis

---

## Voice Interview Mode

Supports:

* AI Voice Questions
* Candidate Voice Responses
* Audio Recording
* Speech-to-Text Transcription
* Transcript Editing

---

## Resume & Job Description Upload

Supported formats:

* PDF
* DOCX
* TXT

The system automatically extracts text and prepares interview context.

---

## Real-Time Communication

Implemented using:

* FastAPI WebSockets
* React Frontend
* Live Interview Streaming

Features:

* Real-time questions
* Real-time evaluations
* Real-time interview updates

---

## AI Evaluation

Each answer is evaluated on:

* Technical Accuracy
* Depth of Knowledge
* Communication Skills
* Confidence
* Job Fit

Example:

```json
{
  "score": 8,
  "technical_accuracy": 8,
  "depth": 7,
  "communication": 9,
  "confidence": 8,
  "job_fit": 8
}
```

---

## Final Hiring Report

Generated automatically at the end of every interview.

Includes:

* Overall Score
* Strengths
* Weaknesses
* Hiring Recommendation
* Interview Summary

---

# System Architecture

```text
                    Resume
                       │
                       ▼
                Resume Parser
                       │
                       ▼
                Interview Setup
                       │
                       ▼
               LangGraph Workflow
                       │
     ┌─────────────────┼─────────────────┐
     ▼                 ▼                 ▼
Interviewer      Evaluator Agent     Report Agent
   Agent
     │
     ▼
WebSocket Server
     │
     ▼
 React Frontend
     │
     ▼
 Voice Interview UI
```

---

# Technology Stack

## Backend

* Python 3.11
* FastAPI
* LangGraph
* LangChain
* Groq API
* Faster-Whisper
* WebSockets
* Pydantic

## Frontend

* React
* Vite
* Axios
* React Router

## AI Models

### LLM

Groq

Example models:

* Llama 3
* Gemma
* Mixtral

### Speech-to-Text

* Faster-Whisper

---

# Project Structure

```text
ARIES/
│
├── backend/
│   │
│   ├── app/
│   │   ├── api/
│   │   │   ├── interview.py
│   │   │   ├── websocket.py
│   │   │   └── voice.py
│   │   │
│   │   ├── agents/
│   │   │   ├── interviewer_agent.py
│   │   │   ├── evaluator_agent.py
│   │   │   └── report_agent.py
│   │   │
│   │   ├── graph/
│   │   │   ├── interview_graph.py
│   │   │   └── state.py
│   │   │
│   │   ├── services/
│   │   │   ├── session_service.py
│   │   │   ├── interview_service.py
│   │   │   ├── file_parser_service.py
│   │   │   └── transcription_service.py
│   │   │
│   │   └── schemas/
│   │
│   └── main.py
│
├── frontend/
│   │
│   ├── src/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── styles/
│   │   ├── App.jsx
│   │   └── main.jsx
│
├── requirements.txt
├── .env
└── README.md
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/your-username/ARIES.git
cd ARIES
```

---

# Backend Setup

Create virtual environment:

```bash
python -m venv venv
```

Activate:

### Windows

```bash
venv\Scripts\activate
```

### Linux/Mac

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create:

```text
.env
```

Add:

```env
GROQ_API_KEY=your_groq_api_key
```

---

## Start Backend

```bash
cd backend

uvicorn main:app --reload
```

Backend runs at:

```text
http://127.0.0.1:8000
```

Swagger docs:

```text
http://127.0.0.1:8000/docs
```

---

# Frontend Setup

Install packages:

```bash
cd frontend

npm install
```

Run frontend:

```bash
npm run dev
```

Frontend runs at:

```text
http://localhost:5173
```

---

# Interview Workflow

1. Upload Resume
2. Upload Job Description
3. Create Interview Session
4. AI Generates First Question
5. Candidate Responds
6. Evaluator Scores Response
7. Follow-up Question Generated
8. Interview Continues
9. Final Report Generated

---

# Completed Phases

### Phase 1

Project Foundation

### Phase 2

Interview Session Management

### Phase 3

LangGraph Workflow

### Phase 4

AI Interviewer Agent

### Phase 5

AI Evaluator Agent

### Phase 6

Interview Flow Controller

### Phase 7

AI Report Generator

### Phase 8

WebSocket Backend

### Phase 9

React Frontend

### Phase 10

Voice Interview Mode

---

# Future Improvements

* SQLite Persistence
* Recruiter Dashboard
* Candidate Analytics
* Resume Intelligence Agent
* Video Interviews
* Advanced Multi-Agent Orchestration
* Docker Deployment
* CI/CD Pipeline
* Cloud Deployment

---

# Author

Built as a hands-on AI Engineering project demonstrating:

* Agentic AI Systems
* LangGraph Workflows
* LLM-Powered Applications
* Real-Time WebSocket Systems
* Voice AI Interfaces
* Full-Stack AI Engineering
