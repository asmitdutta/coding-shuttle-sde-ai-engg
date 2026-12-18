
from pathlib import Path

from quizgecko.multimodal.audio import AUDIO_EXTENSIONS, read_audio
from quizgecko.multimodal.document import DOCUMENT_TYPES, read_document
from quizgecko.multimodal.image import IMAGE_TYPES, read_image
from quizgecko.multimodal.structured import ExtractedContent


def read_file(path: str | Path) -> ExtractedContent:
    """Read a document, image or audio file."""
    suffix = Path(path).suffix.lower()
    if suffix in DOCUMENT_TYPES:
        return read_document(path)
    if suffix in IMAGE_TYPES:
        return read_image(path)
    if suffix in AUDIO_EXTENSIONS:
        return read_audio(path)
    raise ValueError(f"Unsupported file type: {suffix or path}")