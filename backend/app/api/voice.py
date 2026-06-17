from fastapi import APIRouter, UploadFile, File, HTTPException

from app.services.transcription_services import transcribe_audio_file

router = APIRouter(prefix="/voice", tags=["Voice"])


@router.post("/transcribe")
async def transcribe_voice(audio: UploadFile = File(...)):
    try:
        result = await transcribe_audio_file(audio)

        return {
            "transcript": result["text"],
            "language": result["language"],
            "duration": result["duration"]
        }

    except Exception as e:
        print(f"[Voice Transcription Error] {e}")
        raise HTTPException(
            status_code=500,
            detail="Failed to transcribe audio"
        )