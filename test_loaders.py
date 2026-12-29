from kotobaAI.loaders import load_all

documents = load_all("data")

print("Total documents loaded:", len(documents))

for i, document in enumerate(documents):
    print(f"\nDocument {i + 1}")
    print("Metadata:", document.metadata)
    print("Content preview:", document.page_content[:200])