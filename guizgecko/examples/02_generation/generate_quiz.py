import sys

from quizgecko.generation.blueprint import generate_blueprint
from quizgecko.generation.quiz import generate_quiz
from quizgecko.ingestion.pipeline import DEFAULT_WORKSPACE
from quizgecko.rag.retriever import get_workspace_chunks

question_count = int(sys.argv[1]) if len(sys.argv) > 1 else 5

chunks = get_workspace_chunks(DEFAULT_WORKSPACE)
blueprint = generate_blueprint(chunks)
quiz = generate_quiz(blueprint, chunks, question_count)

print(quiz.model_dump_json(indent=2))