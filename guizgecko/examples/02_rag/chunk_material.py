import sys

from quizgecko.ingestion.chunker import chunk_content
from quizgecko.multimodal.extractor import read_file

path = sys.argv[1] if len(sys.argv) > 1 else "sample_data/audio/fireship_rea.mp3"

chunks = chunk_content(read_file(path))  # the same sizes as ingestion uses

for number, chunk in enumerate(chunks, start=1):
    start, end = chunk.metadata.get("start_time"), chunk.metadata.get("end_time")
    times = f", {start}s-{end}s" if start is not None else ""
    print(f"\n--- chunk {number} of {chunk.metadata['filename']}{times} ---")
    print(chunk.page_content)
