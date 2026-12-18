import sys

from quizgecko.ingestion.pipeline import ingest_file

SAMPLE_PACK = [
    "sample_data/pdfs/kubernetes-basics.pdf",
    "sample_data/images/kubernetes-deployment.png",
    "sample_data/audio/kubernetes-explanation.m4a",
]

for path in sys.argv[1:] or SAMPLE_PACK:
    result = ingest_file(path)
    print(f"{result.filename}: {result.chunk_count} chunks")
