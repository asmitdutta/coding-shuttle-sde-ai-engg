
from typing import Literal

from langchain_core.exceptions import OutputParserException
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, ConfigDict, Field

from quizgecko.core.config import settings
from quizgecko.core.llm import get_chat_model, require_model

from quizgecko.core.llm import get_structured_model

SourceType = Literal["pdf", "image", "audio", "text", "docx", "pptx"]

EXTRACTION_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "Extract information from the learning material. "
            "Use only what the material says.",
        ),
        ("human", "{text}"),
    ]
)

class ModelExtraction(BaseModel):
    """What we ask the model to fill in."""

    # Strict JSON schemas require that no extra fields are allowed.
    model_config = ConfigDict(extra="forbid")

    title: str = Field(description="A short title for the material")
    content: str = Field(description="The main information, in clear prose")
    key_terms: list[str] = Field(description="Important terms from the material")


class ExtractedContent(BaseModel):
    """The result. Code, not the model, sets source_type and metadata."""

    source_type: SourceType
    title: str
    content: str
    metadata: dict = Field(default_factory=dict)

    def __str__(self) -> str:
        """What print(content) shows."""
        filename = self.metadata["filename"]
        method = self.metadata.get("extraction_method")
        return f"\n--- {filename} ({method}) ---\n{self.content}"



def extract_structured(text: str) -> ModelExtraction:
    """Ask a model for a title, the main points and the key terms of some text."""
    if not text.strip():
        raise ValueError("There is no text to extract from.")

    # The answer comes back as a validated ModelExtraction object, not as text.
    chain = EXTRACTION_PROMPT | get_structured_model(ModelExtraction)
    try:
        return chain.invoke({"text": text})
    except OutputParserException as error:
        raise RuntimeError(f"The model's answer did not match the schema: {error}") from error