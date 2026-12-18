from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda
from langchain_openrouter import ChatOpenRouter
from openai import OpenAI
from pydantic import BaseModel

from quizgecko.core.config import settings

def get_structured_model(schema: type[BaseModel]):
    """Return the text model, set up to answer with a validated `schema` object."""
    model = require_model(settings.openrouter_text_model, "OPENROUTER_TEXT_MODEL")
    # Only use providers that can follow the schema.
    llm = get_chat_model(model, openrouter_provider={"require_parameters": True})
    return llm.with_structured_output(schema, method="json_schema", strict=True)


def get_chat_model(model: str, **options) -> ChatOpenRouter:
    """Return a LangChain chat model that talks to OpenRouter.

    `options` are passed to ChatOpenRouter, such as `plugins`.
    """
    return ChatOpenRouter(model=model, api_key=settings.openrouter_api_key, **options)

def get_openrouter_client() -> OpenAI:
    """Return an OpenAI SDK client that talks to OpenRouter (for transcription)."""
    return OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=settings.openrouter_api_key,
    )

def require_model(model: str | None, variable: str) -> str:
    """Return the configured model ID, or explain which variable to set."""
    if not model or not model.strip():
        raise ValueError(f"{variable} is not set. Add a model ID to your .env file.")
    return model.strip()

TEXT_OUTPUT = StrOutputParser()
