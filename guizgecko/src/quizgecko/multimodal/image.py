import base64
from pathlib import Path

from langchain_core.prompts import ChatPromptTemplate

from quizgecko.core.config import settings
from quizgecko.multimodal.structured import ExtractedContent
from quizgecko.core.llm import TEXT_OUTPUT, get_chat_model, require_model

IMAGE_TYPES = {
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".webp": "image/webp",
    ".gif": "image/gif",
}

def image_file_to_data_url(path: str | Path) -> str:
    """Encode a local image as a Base64 data URL."""
    path = Path(path)
    media_type = IMAGE_TYPES.get(path.suffix.lower())
    if media_type is None:
        raise ValueError(f"Unsupported image type: {path.suffix or path.name}")

    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{media_type};base64,{encoded}"

IMAGE_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "human",
            [
                {"type": "text", "text": "{prompt}"},
                {"type": "image_url", "image_url": {"url": "{image_url}"}},
            ],
        )
    ]
)

def understand_image(image_url: str, prompt: str) -> str:
    """Ask a vision-capable model to analyze an image.

    `image_url` is a web address or a data URL from image_file_to_data_url().
    """
    if not image_url.startswith(("http://", "https://", "data:image/")):
        raise ValueError("image_url must be an http(s) URL or an image data URL.")
    model = require_model(settings.openrouter_vision_model, "OPENROUTER_VISION_MODEL")

    print("Image found, Using model:", model)

    chain = IMAGE_PROMPT | get_chat_model(model) | TEXT_OUTPUT
    
    return chain.invoke({"prompt": prompt, "image_url": image_url})

READ_PROMPT = (
    "This image is learning material. Write down all the text in it, then describe "
    "what it shows and how the parts connect. Use only what is visible."
)


def read_image(path: str | Path) -> ExtractedContent:
    """An image file as searchable text. Paid."""
    path = Path(path)
    text = understand_image(image_file_to_data_url(path), READ_PROMPT)
    return ExtractedContent(
        source_type="image",
        title=path.stem,
        content=text,
        metadata={"filename": path.name, "extraction_method": "vision"},
    )
