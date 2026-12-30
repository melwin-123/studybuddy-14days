from langchain_chroma import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings



def split_docs(docs):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(docs)
    return chunks


def get_embeddings():
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True}
    )

    return embeddings

def build_index(docs, persist_directory="./chroma_db"):
    chunks = split_docs(docs)

    store = Chroma(
        collection_name="kotobaai",
        embedding_function=get_embeddings(),
        persist_directory=persist_directory
    )

    # Add documents only if the collection is empty
    if not store.get(limit=1)["ids"]:
        store.add_documents(chunks)
        print("Documents added to Chroma!")
    else:
        print("Vector store already contains documents.")

    return store


def get_retriever(store, k=4, search_type="similarity"):
    retriever = store.as_retriever(
        search_type=search_type,
        search_kwargs={"k": k}
    )

    return retriever