import sys

from quizgecko.multimodal.document import extract_pdf_text
from quizgecko.multimodal.structured import extract_structured

path = sys.argv[1] if len(sys.argv) > 1 else "sample_data/pdfs/kubernetes-basics.pdf"

document = extract_pdf_text(path)
result = extract_structured(document.text, source_type="pdf")

print(result.model_dump_json(indent=2))
