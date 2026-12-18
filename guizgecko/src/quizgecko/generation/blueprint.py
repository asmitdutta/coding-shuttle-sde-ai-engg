
from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, ConfigDict

from quizgecko.core.llm import get_structured_model
from quizgecko.generation.material import format_material, limit_chunks



class Subtopic(BaseModel):
    # Strict JSON schemas require that no extra fields are allowed.
    model_config = ConfigDict(extra="forbid")

    name: str
    summary: str


class Topic(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str
    summary: str
    subtopics: list[Subtopic]


class LearningBlueprint(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: str
    topics: list[Topic]


BLUEPRINT_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "Outline the learning material as 3 to 6 main topics, each with 2 to 4 "
            "subtopics. Names are a few words and summaries one or two sentences. "
            "Use only what the material says.",
        ),
        ("human", "{material}"),
    ]
)

def generate_blueprint(chunks: list[Document]) -> LearningBlueprint:
    """Ask the model to outline the material."""
    chain = BLUEPRINT_PROMPT | get_structured_model(LearningBlueprint)
    return chain.invoke({"material": format_material(limit_chunks(chunks))})