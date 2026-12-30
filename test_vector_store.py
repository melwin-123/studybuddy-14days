# from langchain_chroma import Chroma

# from kotobaAI.loaders import load_all
# from kotobaAI.kb import split_docs, get_embeddings


# # Load documents
# docs = load_all("data")

# # Split documents
# chunks = split_docs(docs)

# print("Documents:", len(docs))
# print("Chunks:", len(chunks))


# # Create Chroma vector store
# store = Chroma(
#     collection_name="kotobaai",
#     embedding_function=get_embeddings(),
#     persist_directory="./chroma_db"
# )


# # Add documents only if the store is empty
# if not store.get(limit=1)["ids"]:
#     store.add_documents(chunks)
#     print("Documents added to Chroma!")

# else:
#     print("Vector store already contains documents.")


# # Test semantic search
# question = "How does the Japanese writing system work?"

# results = store.similarity_search(question, k=3)

# print("\n===== SEARCH RESULTS =====")

# for doc in results:
#     print("\nSource:", doc.metadata.get("source"))
#     print("Page:", doc.metadata.get("page"))
#     print("Content:", doc.page_content[:300])

from langchain_chroma import Chroma
from kotobaAI.kb import get_embeddings

store = Chroma(
    collection_name="kotobaai",
    embedding_function=get_embeddings(),
    persist_directory="./chroma_db"
)

# Get stored records and metadata
data = store.get(include=["metadatas", "embeddings"])

print("Total stored vectors:", len(data["ids"]))

# Count chunks per source file
file_counts = {}

for metadata in data["metadatas"]:
    source = metadata.get("source", "Unknown")
    file_counts[source] = file_counts.get(source, 0) + 1

print("\n===== FILE-WISE VECTOR COUNT =====")

for source, count in file_counts.items():
    print(f"{source}: {count} vectors")

# Verify embeddings
print("\n===== EMBEDDING CHECK =====")

if data["embeddings"] is not None:
    print("Embeddings stored:", len(data["embeddings"]))
    print("Embedding dimensions:", len(data["embeddings"][0]))
else:
    print("No embeddings returned.")