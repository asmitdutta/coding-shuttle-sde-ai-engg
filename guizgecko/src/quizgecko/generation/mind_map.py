
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, ConfigDict

from quizgecko.core.llm import get_structured_model
from quizgecko.generation.blueprint import LearningBlueprint


class MindMap(BaseModel):
    model_config = ConfigDict(extra="forbid")

    mermaid: str


MIND_MAP_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "Draw this outline as a mind map, written as a Mermaid `flowchart LR`. "
            "Branch from the title to the topics and subtopics, and add a short "
            "concrete fact after each subtopic. Label the arrows with short verb "
            "phrases. Choose emojis and colours yourself, so each topic's branch is "
            "easy to tell apart and the text stays readable. Put every label in "
            "double quotes. Return only Mermaid code.",
        ),
        ("human", "{blueprint}"),
    ]
)


def generate_mind_map(blueprint: LearningBlueprint) -> MindMap:
    """Ask the model to draw the blueprint."""
    chain = MIND_MAP_PROMPT | get_structured_model(MindMap)
    return chain.invoke({"blueprint": blueprint.model_dump_json()})
