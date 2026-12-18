import sys

from quizgecko.multimodal.document import read_pdf_with_model

path = sys.argv[1] if len(sys.argv) > 1 else "sample_data/pdfs/kubernetes-scanned.pdf"

print(read_pdf_with_model(path))
