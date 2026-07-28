from pathlib import Path
from docx import Document as DocxDocument
from docx.table import Table
from docx.text.paragraph import Paragraph
from docx.oxml.text.paragraph import CT_P
from docx.oxml.table import CT_Tbl
from langchain_core.documents import Document
from langchain_community.document_loaders import (
    CSVLoader,
    TextLoader,
    UnstructuredMarkdownLoader,
)


def load_docx_with_tables(filepath):
    doc = DocxDocument(str(filepath))

    documents = []
    current_heading = None
    current_content = []

    def save_section():
        if current_heading and current_content:
            documents.append(
                Document(
                    page_content="\n\n".join(current_content),
                    metadata={
                        "source": str(filepath),
                        "section": current_heading
                    }
                )
            )

    for child in doc.element.body.iterchildren():
        if isinstance(child, CT_P):
            para = Paragraph(child, doc)
            text = para.text.strip()

            if not text:
                continue

            if para.style.name == "Heading 1":
                if text.lower() == "table of contents":
                    current_heading = None
                    current_content = []
                    continue
                save_section()
                current_heading = text
                current_content = [text]
            else:
                if current_heading is not None:
                    current_content.append(text)

        elif isinstance(child, CT_Tbl):
            if current_heading is None:
                continue
            table = Table(child, doc)
            headers = [
                cell.text.strip()
                for cell in table.rows[0].cells
            ]

            for row in table.rows[1:]:
                values = [
                    cell.text.strip()
                    for cell in row.cells
                ]

                row_text = []

                for header, value in zip(headers, values):
                    if header and value:
                        row_text.append(
                            f"{header}: {value}"
                        )

                if row_text:
                    current_content.append(
                        " | ".join(row_text)
                    )

    save_section()

    return documents

DATA_PATH = Path("./data")

documents = []

for file in DATA_PATH.rglob("*"):
    suffix = file.suffix.lower()

    if suffix == ".csv":
        loader = CSVLoader(str(file))
        loaded_docs = loader.load()

    elif suffix == ".docx":
        loaded_docs = load_docx_with_tables(file)

    elif suffix == ".txt":
        loader = TextLoader(
            str(file),
            encoding="utf-8"
        )

        loaded_docs = loader.load()

    elif suffix == ".md":
        loader = UnstructuredMarkdownLoader(str(file))
        loaded_docs = loader.load()

    else:
        continue


    department = file.parent.name

    for doc in loaded_docs:
        doc.metadata["department"] = department
        doc.metadata["file_name"] = file.name
        doc.metadata["file_type"] = suffix

    documents.extend(loaded_docs)


print(f"\nLoaded {len(documents)} documents.\n")

# for doc in documents:
#     print(doc.metadata)
