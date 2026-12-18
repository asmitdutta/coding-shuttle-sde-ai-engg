import re
from uuid import NAMESPACE_URL, uuid5

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from quizgecko.multimodal.structured import ExtractedContent

TIMES = re.compile(r"\[(\d+)s-(\d+)s\] ?") 

def chunk_content(
    item: ExtractedContent, chunk_size: int = 1200, chunk_overlap: int = 300
) -> list[Document]:
    """Split one file's content into LangChain documents, one per chunk."""
    # Tries to cut at paragraphs, then lines, then sentences, then words.
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", ". ", " ", ""],
        keep_separator="end",  # the full stop stays with its sentence
    )
    # The pipeline sets source_id. The example script has only the filename.
    source = item.metadata.get("source_id", item.metadata["filename"])

    chunks = []
    for number, piece in enumerate(splitter.create_documents([item.content])):
        # The same source always gives the same IDs, so re-indexing overwrites.
        chunk_id = str(uuid5(NAMESPACE_URL, f"{source}/{number}"))
        metadata = {
            **item.metadata,
            "source_type": item.source_type,
            "title": item.title,
            "chunk_id": chunk_id,
        }

        #  Handle Audio timeline
        times = TIMES.findall(piece.page_content)  # e.g. [("0", "30"), ("30", "59")]
        if times:
            metadata["start_time"] = int(times[0][0])
            metadata["end_time"] = int(times[-1][1])
        text = TIMES.sub("", piece.page_content).strip()  # keep only the speech
        chunks.append(Document(id=chunk_id, page_content=text, metadata=metadata))
    return chunks

# 1 chunk: 
# [0:00-0:45] hi hello how are you
# [0:00-0:20] hi [0:22-0:34] hello [0:34-0:45] how are you