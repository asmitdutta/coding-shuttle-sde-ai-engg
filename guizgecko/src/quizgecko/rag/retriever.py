from langchain_core.documents import Document
from langchain_qdrant import QdrantVectorStore

from quizgecko.rag.vector_store import get_vector_store, workspace_filter


def retrieve(
    question: str,
    workspace_id: str,
    k: int = 4,
    store: QdrantVectorStore | None = None,
) -> list[Document]:
    """The `k` chunks closest in meaning to the question."""
    if not question.strip():
        raise ValueError("The question is empty.")
    store = store or get_vector_store()
    return store.similarity_search(question, k=k, filter=workspace_filter(workspace_id))


def get_workspace_chunks(
    workspace_id: str, store: QdrantVectorStore | None = None
) -> list[Document]:
    """Every chunk in the workspace, for tasks that must cover all of it."""
    store = store or get_vector_store()

    documents = []
    offset = None
    while True:  # Qdrant returns the collection one page at a time
        points, offset = store.client.scroll(
            store.collection_name,
            scroll_filter=workspace_filter(workspace_id),
            limit=200,
            offset=offset,
        )
        for point in points:
            document = Document(
                id=str(point.id),
                page_content=point.payload["page_content"],
                metadata=point.payload["metadata"],
            )
            documents.append(document)
        if offset is None:  # that was the last page
            return documents
