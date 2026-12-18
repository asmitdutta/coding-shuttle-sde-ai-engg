from pathlib import Path
from uuid import NAMESPACE_URL, uuid5

from langchain_qdrant import QdrantVectorStore
from pydantic import BaseModel

from quizgecko.ingestion.chunker import chunk_content
from quizgecko.multimodal.extractor import read_file
from quizgecko.rag.vector_store import get_vector_store, replace_source

# Scripts use one workspace. The application gives each user their own later
DEFAULT_WORKSPACE = "demo"


class IngestResult(BaseModel):
    source_id: str
    filename: str
    chunk_count: int


def ingest_file(
    path: str | Path,
    workspace_id: str = DEFAULT_WORKSPACE,
    source_id: str | None = None,
    store: QdrantVectorStore | None = None,
) -> IngestResult:
    """Index one file. Indexing the same file again replaces it."""
    path = Path(path)
    # Connect first: if Qdrant is not running, fail before paying for extraction.
    store = store or get_vector_store()
    source_id = source_id or str(uuid5(NAMESPACE_URL, f"{workspace_id}/{path.name}"))

    content = read_file(path)
    content.metadata.update(source_id=source_id, workspace_id=workspace_id)
    chunks = chunk_content(content)
    
    replace_source(store, chunks, workspace_id, source_id)

    return IngestResult(source_id=source_id, filename=path.name, chunk_count=len(chunks))
