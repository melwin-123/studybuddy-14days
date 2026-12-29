from langchain_huggingface import HuggingFaceEmbeddings
from sklearn.metrics.pairwise import cosine_similarity

sentences = [
    "Hiragana is one of the Japanese writing systems.",
    "Japanese learners use Hiragana to read and write Japanese.",
    "Hiragana contains 46 basic characters.",
    "Football is played between two teams.",
    "Cooking requires ingredients and proper preparation.",
    "The solar system contains planets and the Sun."
]

# Load a lightweight embedding model on CPU
embeddings_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2",
    model_kwargs={"device": "cpu"},
    encode_kwargs={"normalize_embeddings": True}
)

# Convert sentences into embeddings
vectors = embeddings_model.embed_documents(sentences)

print("Number of embeddings:", len(vectors))
print("Embedding dimensions:", len(vectors[0]))

# Calculate similarity between every unique pair
similarities = cosine_similarity(vectors)

print("\n===== COSINE SIMILARITY =====")

for i in range(len(sentences)):
    for j in range(i + 1, len(sentences)):
        print(f"\nSentence {i + 1} vs Sentence {j + 1}")
        print(f"Similarity: {similarities[i][j]:.4f}")