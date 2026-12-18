
import math

from langchain_core.documents import Document

MAX_MATERIAL_CHARS = 100_000

def format_material(chunks: list[Document]) -> str:
    """Label every chunk with its source ID, so the model can refer to it."""
    blocks = []
    for chunk in chunks:
        source_id = chunk.metadata["source_id"]
        filename = chunk.metadata["filename"]
        blocks.append(f"[source_id: {source_id}] ({filename})\n{chunk.page_content}")
    return "\n\n".join(blocks)


def limit_chunks(
    chunks: list[Document], max_chars: int = MAX_MATERIAL_CHARS
) -> list[Document]:
    if not chunks:
        raise ValueError("This workspace has no material. Index some files first.")
    total = 0
    for chunk in chunks:
        total += len(chunk.page_content)
    step = math.ceil(total / max_chars)
    return chunks[::step]


def get_source_ids(chunks: list[Document]) -> set[str]:
    """The sources these chunks came from."""
    source_ids = set()
    for chunk in chunks:
        source_ids.add(chunk.metadata["source_id"])
    return source_ids


def cites_real_sources(cited: list[str], source_ids: set[str]) -> bool:
    """True if the model cited at least one source and invented none."""
    return len(cited) > 0 and set(cited).issubset(source_ids)
