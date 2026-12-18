from quizgecko.generation.blueprint import generate_blueprint
from quizgecko.generation.mind_map import generate_mind_map

from quizgecko.ingestion.pipeline import DEFAULT_WORKSPACE
from quizgecko.rag.retriever import get_workspace_chunks

blueprint = generate_blueprint(get_workspace_chunks(DEFAULT_WORKSPACE))
mind_map = generate_mind_map(blueprint)

print(mind_map.mermaid)
