from kotobaAI.loaders import load_all
from kotobaAI.kb import build_index, get_retriever

docs = load_all("data")
store = build_index(docs)

retriever = get_retriever(store, k=3)

questions = [
    "What are the two kana scripts used in Japanese?",
    "Why is writing everything in Hiragana difficult to read?",
    "What is Katakana commonly used for?",
    "What Japanese words are written using Kanji?",
    "How are Kanji used alongside Hiragana and Katakana?"
]

for number, question in enumerate(questions, start=1):

    print(f"\n{'=' * 60}")
    print(f"QUESTION {number}: {question}")
    print("=" * 60)

    results = retriever.invoke(question)

    for i, doc in enumerate(results, start=1):
        print(f"\nResult {i}")
        print("Source:", doc.metadata.get("source"))
        print("Page:", doc.metadata.get("page"))
        print("Content:", doc.page_content[:350])