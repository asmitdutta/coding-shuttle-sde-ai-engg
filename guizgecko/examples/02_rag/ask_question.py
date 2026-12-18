import sys

from quizgecko.ingestion.pipeline import DEFAULT_WORKSPACE
from quizgecko.rag.answer import answer_question

question = sys.argv[1] if len(sys.argv) > 1 else "What is a Kubernetes Deployment?"

result = answer_question(question, DEFAULT_WORKSPACE)

print(result.answer)
print("\nSources:" if result.sources else "\nSources: no source found")
for source in result.sources:
    times = ""
    if source.start_time is not None:
        times = f", {source.start_time:.0f}s-{source.end_time:.0f}s"
    print(f"- {source.filename}{times}")
    print(f'    "{" ".join(source.text.split())[:120]}..."')