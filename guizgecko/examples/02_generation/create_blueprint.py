
from quizgecko.generation.blueprint import generate_blueprint
from quizgecko.ingestion.pipeline import DEFAULT_WORKSPACE
from quizgecko.rag.retriever import get_workspace_chunks

blueprint = generate_blueprint(get_workspace_chunks(DEFAULT_WORKSPACE))

print(blueprint.title)
for topic in blueprint.topics:
    print(f"- {topic.name}: {topic.summary}")
    for subtopic in topic.subtopics:
        print(f"  - {subtopic.name}: {subtopic.summary}")
