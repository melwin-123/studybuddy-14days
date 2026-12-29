from kotobaAI.loaders import load_all
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Load your documents
docs = load_all("data")

print("Original documents:", len(docs))

# Test three chunk sizes
for size in [300, 1000, 2000]:

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=size,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(docs)

    print(f"\nChunk size: {size}")
    print("Number of chunks:", len(chunks))

    # Display first two chunks
    for i, chunk in enumerate(chunks[:2]):
        print(f"\nChunk {i + 1}:")
        print(chunk.page_content[:300])