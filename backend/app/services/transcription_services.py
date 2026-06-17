import tempfile
from faster_whisper import WhisperModel


model = WhisperModel(
    "base",
    device="cpu",
    compute_type="int8"
)


async def transcribe_audio_file(audio_file):
    audio_bytes = await audio_file.read()

    with tempfile.NamedTemporaryFile(delete=False, suffix=".webm") as temp_audio:
        temp_audio.write(audio_bytes)
        temp_audio_path = temp_audio.name

    segments, info = model.transcribe(
        temp_audio_path,
        beam_size=5,
        language="en"
    )

    transcript = " ".join([segment.text.strip() for segment in segments])

    return {
        "text": transcript.strip(),
        "language": info.language,
        "duration": info.duration
    }