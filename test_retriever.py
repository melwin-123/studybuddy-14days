# from kotobaAI.loaders import load_all
# from kotobaAI.kb import build_index, get_retriever

# # Load documents
# docs = load_all("data")

# # Build or reuse Chroma index
# store = build_index(docs)

# # Create retriever
# retriever = get_retriever(store, k=4)

# # Ask a question
# question = "What are the different Japanese writing systems?"

# # Retrieve relevant chunks
# results = retriever.invoke(question)

# print("\n===== RETRIEVED RESULTS =====")

# for i, doc in enumerate(results, start=1):
#     print(f"\nResult {i}")
#     print("Source:", doc.metadata.get("source"))
#     print("Page:", doc.metadata.get("page"))
#     print("Content:", doc.page_content[:300])

from kotobaAI.loaders import load_all
from kotobaAI.kb import build_index, get_retriever

docs = load_all("data")
store = build_index(docs)

question = "What are the different Japanese writing systems?"

# Test different retrieval settings
tests = [
    ("Similarity", 2, "similarity"),
    ("Similarity", 6, "similarity"),
    ("MMR", 2, "mmr"),
    ("MMR", 6, "mmr")
]

for method, k, search_type in tests:

    print(f"\n===== {method} | k={k} =====")

    retriever = get_retriever(
        store,
        k=k,
        search_type=search_type
    )

    results = retriever.invoke(question)

    for i, doc in enumerate(results, start=1):
        print(f"\nResult {i}")
        print("Source:", doc.metadata.get("source"))
        print("Page:", doc.metadata.get("page"))
        print("Content:", doc.page_content[:200])