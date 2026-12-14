import pymupdf
from pathlib import Path

def load_pdf(filename: Path) -> list[str]:

    pages = []

    with pymupdf.open(filename) as doc:
        for pagenumber, page in enumerate(doc, start=1):

            content = page.get_text("text").strip()

            pages.append({
                "page_number": pagenumber,
                "content": content,
                "source": str(filename)
            })

    return pages

def load_documents(filepath: Path) -> list[str]:

    print("Loading documents...")
    if not filepath.exists():
        raise FileNotFoundError(f"Directory not found: {filepath}")

    pdf_files = list(filepath.glob("*.pdf"))

    if not pdf_files:
        print("No pdf files found\n")
        return []

    documents = []

    for pdf in pdf_files:
        #print(f"Loading file: {pdf}")
        pages = load_pdf(pdf)

        documents.extend(pages)

    return documents
    