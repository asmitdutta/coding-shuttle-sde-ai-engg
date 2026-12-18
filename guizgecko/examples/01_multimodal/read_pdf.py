import sys

from quizgecko.multimodal.document import extract_pdf_text

path = sys.argv[1] if len(sys.argv) > 1 else "sample_data/pdfs/kubernetes-basics.pdf"

document = extract_pdf_text(path)

print(document.metadata)
for page in document.pages:
    print(f"\n--- page {page.page_number} ---\n{page.text}")