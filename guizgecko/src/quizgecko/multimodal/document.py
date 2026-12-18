import base64
from pathlib import Path

from langchain_core.prompts import ChatPromptTemplate

from quizgecko.core.config import settings
from quizgecko.core.llm import TEXT_OUTPUT, get_chat_model, require_model
from quizgecko.multimodal.structured import ExtractedContent

# extension -> (source type, media type)
DOCUMENT_TYPES = {
    ".pdf": ("pdf", "application/pdf"),
    ".docx": (
        "docx",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    ),
    ".pptx": (
        "pptx",
        "application/vnd.openxmlformats-officedocument.presentationml.presentation",
    ),
    ".txt": ("text", "text/plain"),
    ".md": ("text", "text/markdown"),
    ".markdown": ("text", "text/markdown"),
}

READ_PROMPT = (
    "Write out the text of this document faithfully, keeping its headings and "
    "tables, and describe any pictures or diagrams. Reply with the document's "
    "content only: if it has no pictures, do not mention pictures. Do not add "
    "information that is not in the document."
)

# One human message with two parts: the instruction and the file.
DOCUMENT_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "human",
            [
                {"type": "text", "text": "{prompt}"},
                {
                    "type": "file",
                    "base64": "{file_base64}",
                    "mime_type": "{mime_type}",
                    "filename": "{filename}",
                },
            ],
        )
    ]
)


def read_document(path: str | Path) -> ExtractedContent:
    """Read a document with OCR and a model. Paid."""
    path = Path(path)
    if path.suffix.lower() not in DOCUMENT_TYPES:
        raise ValueError(f"Unsupported document type: {path.suffix or path.name}")
    source_type, mime_type = DOCUMENT_TYPES[path.suffix.lower()]
    data = path.read_bytes()
    if not data:
        raise ValueError(f"{path.name} is empty.")
    model = require_model(settings.openrouter_vision_model, "OPENROUTER_VISION_MODEL")

    llm = get_chat_model(model, plugins=
                         [{"id": "file-parser", 
                           "pdf": {"engine": "mistral-ocr"}}]
                         )

    reply = (DOCUMENT_PROMPT | llm).invoke(
        {
            "prompt": READ_PROMPT,
            "file_base64": base64.b64encode(data).decode("ascii"),
            "mime_type": mime_type,
            "filename": path.name,
        }
    )
    # A model's answer has a length limit: never index half a document.
    if reply.response_metadata.get("finish_reason") == "length":
        raise ValueError(f"{path.name} is too long to read at once. Split it.")

    text = TEXT_OUTPUT.invoke(reply)
    return ExtractedContent(
        source_type=source_type,
        title=path.stem,
        content=text,
        metadata={"filename": path.name, "extraction_method": "llm"},
    )
