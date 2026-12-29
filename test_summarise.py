
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Load our extracted 18-page PDF
loader = PyPDFLoader(
    "data/japanese_intro.pdf"
)

documents = loader.load()

print("Total pages:", len(documents))

# Split each page into smaller chunks
splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=150
)

chunks = splitter.split_documents(documents)

total_chars = sum(len(chunk.page_content) for chunk in chunks)

print("Total chunks:", len(chunks))
print("Total characters:", total_chars)
print("Estimated tokens:", total_chars // 4)

for i, chunk in enumerate(chunks):
    print(
        f"Chunk {i + 1}: "
        f"Page {chunk.metadata.get('page', 'Unknown') + 1}, "
        f"{len(chunk.page_content)} characters"
    )

# GROUP CHUNKS INTO BATCHES

batch_size = 8

batches = [
    chunks[i:i + batch_size]
    for i in range(0, len(chunks), batch_size)
]

print("\n===== BATCH TOKEN ESTIMATES =====")

for i, batch in enumerate(batches):
    batch_text = "\n\n".join(
        chunk.page_content for chunk in batch
    )

    characters = len(batch_text)
    estimated_tokens = characters // 4

    print(f"\nBatch {i + 1}")
    print("Chunks:", len(batch))
    print("Characters:", characters)
    print("Estimated tokens:", estimated_tokens)

print("\nTotal batches:", len(batches))