from pathlib import Path

from langchain_core.prompts import ChatPromptTemplate

from quizgecko.core.config import settings
from quizgecko.core.llm import (
    TEXT_OUTPUT,
    get_chat_model,
    get_openrouter_client,
    require_model,
)
from quizgecko.multimodal.structured import ExtractedContent

AUDIO_EXTENSIONS = {".wav", ".mp3", ".flac", ".m4a", ".ogg", ".webm", ".aac"}
MAX_AUDIO_BYTES = 25 * 1024 * 1024  # upload limit of the transcription endpoint

SUMMARY_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "Summarize the transcript in a few short bullet points. Use only what it says.",
        ),
        ("human", "{transcript}"),
    ]
)


def read_audio(path: str | Path) -> ExtractedContent:
    """Transcribe an audio file. Paid.

    If the model gives timestamps, each segment starts with its times: [0s-30s] ...
    """
    path = Path(path)
    if path.suffix.lower() not in AUDIO_EXTENSIONS:
        raise ValueError(f"Unsupported audio type: {path.suffix or path.name}")
    if not path.is_file():
        raise FileNotFoundError(f"Audio file not found: {path}")
    if path.stat().st_size > MAX_AUDIO_BYTES:
        raise ValueError(f"{path.name} is over 25 MB. Split or compress it first.")
    model = require_model(settings.openrouter_audio_model, "OPENROUTER_AUDIO_MODEL")

    # "verbose_json" asks for timestamps. Some models reject it.
    response = get_openrouter_client().audio.transcriptions.create(
        model=model,
        file=path,
        response_format="verbose_json",
        timestamp_granularities=["segment"],
    )

    text = (response.text or "").strip()
    if not text:
        raise RuntimeError("The transcription came back empty. Does the file have speech?")

    segments = getattr(response, "segments", None) or []
    if segments:  # no timestamps: keep the plain text, do not invent any
        # Joined with spaces: a segment can end in the middle of a sentence.
        lines = []
        for segment in segments:
            times = f"[{segment.start:.0f}s-{segment.end:.0f}s]"
            lines.append(f"{times} {segment.text.strip()}")
        text = " ".join(lines)

# [0:05-1:15] actual content here, lasdjflkasdjfk asldfjklasdf [2:14-3:20] lasdjf asldjfals dfl asdflj]

    return ExtractedContent(
        source_type="audio",
        title=path.stem,
        content=text,
        metadata={"filename": path.name, "extraction_method": "transcription"},
    )


def summarize_audio(path: str | Path) -> str:
    """Transcribe an audio file, then summarize it with a text model."""
    # Checked first, so a missing setting fails before we pay for transcription.
    model = require_model(settings.openrouter_text_model, "OPENROUTER_TEXT_MODEL")

    transcript = read_audio(path).content
    chain = SUMMARY_PROMPT | get_chat_model(model) | TEXT_OUTPUT
    return chain.invoke({"transcript": transcript})
