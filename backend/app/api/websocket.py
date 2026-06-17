from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from app.services.interview_service import start_interview, submit_answer
from app.services.session_service import get_interview_session

router = APIRouter(tags=["WebSocket"])


@router.websocket("/ws/interview/{session_id}")
async def interview_websocket(websocket: WebSocket, session_id: str):
    await websocket.accept()

    session = get_interview_session(session_id)

    if not session:
        await websocket.send_json({
            "type": "error",
            "message": "Interview session not found"
        })
        await websocket.close()
        return

    try:
        if session.get("status") == "created":
            session = start_interview(session_id)

            await websocket.send_json({
                "type": "question",
                "session_id": session_id,
                "status": session["status"],
                "question": session["current_question"],
                "question_count": session["question_count"],
                "interview_stage": session["interview_stage"],
                "difficulty_level": session["difficulty_level"],
            })

        while True:
            data = await websocket.receive_json()

            if data.get("type") == "answer":
                answer = data.get("answer", "").strip()

                if not answer:
                    await websocket.send_json({
                        "type": "error",
                        "message": "Answer cannot be empty"
                    })
                    continue

                session = submit_answer(session_id, answer)

                if session["is_complete"]:
                    await websocket.send_json({
                        "type": "completed",
                        "session_id": session_id,
                        "status": session["status"],
                        "latest_evaluation": session["latest_evaluation"],
                        "final_report": session["final_report"],
                    })
                else:
                    await websocket.send_json({
                        "type": "question",
                        "session_id": session_id,
                        "status": session["status"],
                        "question": session["current_question"],
                        "question_count": session["question_count"],
                        "interview_stage": session["interview_stage"],
                        "difficulty_level": session["difficulty_level"],
                        "latest_evaluation": session["latest_evaluation"],
                    })

            elif data.get("type") == "ping":
                await websocket.send_json({
                    "type": "pong"
                })

            else:
                await websocket.send_json({
                    "type": "error",
                    "message": "Unsupported message type"
                })

    except WebSocketDisconnect:
        print(f"WebSocket disconnected for session {session_id}")

    except Exception as e:
        print(f"[WebSocket Error] {e}")
        await websocket.send_json({
            "type": "error",
            "message": "Internal WebSocket error"
        })
        await websocket.close()