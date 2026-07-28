from .ingest import documents
from collections import Counter
from langchain_text_splitters import RecursiveCharacterTextSplitter


text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
    separators=[
        "\n\n",
        "\n",
        ". ",
        " ",
        ""
    ],
)

chunks = text_splitter.split_documents(documents)

print(f"Split into {len(chunks)} chunks.")


