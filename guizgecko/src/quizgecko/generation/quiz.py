
from langchain_core.documents import Document
from langchain_core.exceptions import OutputParserException
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, ConfigDict, model_validator

from quizgecko.core.llm import get_structured_model
from quizgecko.generation.blueprint import LearningBlueprint
from quizgecko.generation.material import (
    cites_real_sources,
    format_material,
    get_source_ids,
    limit_chunks,
)

OPTIONS_PER_QUESTION = 4


class InvalidArtifactError(ValueError):
    """The model's output failed our checks."""


class QuizQuestion(BaseModel):
    # Strict JSON schemas require that no extra fields are allowed.
    model_config = ConfigDict(extra="forbid")

    question: str
    options: list[str]
    correct_answer: str
    explanation: str
    source_ids: list[str]

    # A schema can say "a list of strings" but not these rules, so code checks them.
    @model_validator(mode="after")
    def check_options(self):
        if len(self.options) != OPTIONS_PER_QUESTION:
            raise ValueError(f"A question needs {OPTIONS_PER_QUESTION} options.")
        if len(set(self.options)) != len(self.options):
            raise ValueError("The options must be different from each other.")
        if self.correct_answer not in self.options:
            raise ValueError("correct_answer must be one of the options.")
        return self


class Quiz(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: str
    questions: list[QuizQuestion]


QUIZ_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "Write a multiple-choice quiz from the learning material only, spread "
            "across the topics in the outline. Each question has exactly 4 different "
            "options, and correct_answer is copied exactly from one of them. In "
            "source_ids, put the source_id of the material the question comes from.",
        ),
        (
            "human",
            "Write {question_count} {difficulty} questions.\n{guidance}\n\n"
            "Outline:\n{outline}\n\nMaterial:\n{material}",
        ),
    ]
)


def generate_quiz(
    blueprint: LearningBlueprint,
    chunks: list[Document],
    question_count: int = 5,
    difficulty: str = "intermediate",
    guidance: str = "",
) -> Quiz:
    """Generate a quiz. `guidance` adds extra instructions."""
    if not 1 <= question_count <= 20:
        raise ValueError("question_count must be between 1 and 20.")
    chunks = limit_chunks(chunks)

    chain = QUIZ_PROMPT | get_structured_model(Quiz)
    try:
        quiz = chain.invoke(
            {
                "question_count": question_count,
                "difficulty": difficulty,
                "guidance": guidance,
                "outline": blueprint.model_dump_json(),
                "material": format_material(chunks),
            }
        )
    except OutputParserException as error:
        raise InvalidArtifactError(f"The quiz was not valid: {error}") from error

    return quiz
