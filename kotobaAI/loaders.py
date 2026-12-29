from pathlib import Path
from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader
)

def load_all(folder):
    documents = []

    folder_path = Path(folder)

    if not folder_path.exists():
        raise FileNotFoundError(f"Folder not found: {folder}")

    for file_path in folder_path.rglob("*"):

        if file_path.suffix.lower() == ".pdf":
            loader = PyPDFLoader(str(file_path))
            documents.extend(loader.load())

        elif file_path.suffix.lower() == ".txt":
            loader = TextLoader(
                str(file_path),
                encoding="utf-8"
            )
            documents.extend(loader.load())

    return documents