from kotobaAI.loaders import load_all
from kotobaAI.kb import build_index, get_retriever
from kotobaAI.rag import create_rag_chain


# Load documents
docs = load_all("data")

# Connect to existing Chroma vector database
store = build_index(docs)

# Create retriever
retriever = get_retriever(store, k=4)

# Create RAG chain
rag_chain = create_rag_chain(retriever)


# Test questions
questions = [
    # Answerable questions
    "What are the two kana scripts used in Japanese?",
    "Why is writing everything in Hiragana difficult to read?",
    "What is Katakana commonly used for?",
    "What Japanese words are written using Kanji?",
    "How are Kanji used alongside Hiragana and Katakana?",

    # Unanswerable questions
    "What is the Japanese word for photosynthesis?",
    "What are the JLPT N4 exam dates in India for 2027?"
]


# Run tests
for index, question in enumerate(questions, start=1):

    print("\n" + "=" * 60)
    print(f"QUESTION {index}: {question}")

    result = rag_chain.invoke({
        "question": question
    })

    print("\nANSWER:")
    print(result["answer"])

    print("\nSOURCES:")

    for doc in result["retrieved_docs"]:
        source = doc.metadata.get("source", "Unknown")
        page = doc.metadata.get("page", "Not available")

        print(f"File: {source} | Page: {page}")