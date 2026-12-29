from kotobaAI.loaders import load_all
from kotobaAI.kb import split_docs, get_embeddings

# Load documents
docs = load_all("data")

# Test document splitting
chunks = split_docs(docs)

print("Original documents:", len(docs))
print("Total chunks:", len(chunks))
print("First chunk:", chunks[0].page_content[:300])

# Test embeddings
embeddings = get_embeddings()

vector = embeddings.embed_query("What is Hiragana?")

print("\nEmbedding dimensions:", len(vector))
print("Embedding generated successfully!")