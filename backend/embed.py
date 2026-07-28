from pathlib import Path

from .chunk import chunks
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent

CHROMA_PATH = str(BASE_DIR / "chroma_db")
COLLECTION_NAME = "acme_company_docs"


def get_embedding_model():
    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )


def get_vectorstore():
    embedding_model = get_embedding_model()

    if Path(CHROMA_PATH).exists():

        print("Loading existing Chroma database...\n")

        vectorstore = Chroma(
            collection_name=COLLECTION_NAME,
            persist_directory=CHROMA_PATH,
            embedding_function=embedding_model,
        )

    else:

        print("No existing database found.")
        print("Generating embeddings...\n")

        vectorstore = Chroma.from_documents(
            documents=chunks,
            embedding=embedding_model,
            collection_name=COLLECTION_NAME,
            persist_directory=CHROMA_PATH,
        )
        print(f"Stored {vectorstore._collection.count()} chunks.")

    return vectorstore


vectorstore = get_vectorstore()

