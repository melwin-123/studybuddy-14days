# Day 10 – Vector Databases, Chroma and Semantic Search

## What I learned

Today, I learned how vector databases store text as numerical embeddings and how semantic search finds information based on the meaning of a question rather than just matching exact keywords.

I also explored:
- **Chroma:** A vector database used to store and retrieve document embeddings.
- **Similarity Search:** Retrieves chunks that are most similar to the query.
- **MMR (Maximal Marginal Relevance):** Retrieves relevant chunks while trying to reduce repetition and improve diversity.
- **Retriever k value:** Controls how many document chunks are returned for a query.

## What I implemented in KotobaAI

### 1. Created document embeddings
- Used the `sentence-transformers/all-MiniLM-L6-v2` model to convert document chunks into numerical vectors.
- Generated 384-dimensional embeddings.
- Used CPU-based embedding generation instead of relying on a heavy local LLM.

### 2. Built a Chroma vector database
- Reused the document chunks created during Day 9.
- Created a Chroma collection named `kotobaai`.
- Stored the document chunks along with their embeddings and metadata.
- Configured `persist_directory="./chroma_db"` to save the vector database locally.

### 3. Implemented retrieval functions
Added two functions in `kotobaAI/kb.py`:

- `build_index()`: Creates the Chroma vector store and adds document chunks when the collection is empty. It also reuses the existing collection on subsequent runs to avoid inserting duplicates.
- `get_retriever()`: Creates a retriever with configurable `k` and search type.

## Experiments and testing

### 1. Compared similarity search and MMR
Tested both retrieval methods using:
- Similarity search with k=2
- Similarity search with k=6
- MMR search with k=2
- MMR search with k=6

**Observation:** Similarity search returned more focused results for my test question, while MMR provided more diverse results. However, some MMR results were less relevant to the query.

### 2. Tested five Japanese-learning questions

Used questions about:
1. The two kana scripts used in Japanese.
2. Why writing everything in Hiragana makes Japanese difficult to read.
3. The common usage of Katakana.
4. Which Japanese words are written using Kanji.
5. How Kanji are used alongside Hiragana and Katakana.

Printed the retrieved document content, source file, and PDF page number for each result.

**Result:** All five questions retrieved relevant information from the knowledge base.

### 3. Verified Chroma storage

Checked the stored vectors and confirmed:

| Verification | Result |
|---|---:|
| Total stored vectors | 49 |
| PDF vectors | 48 |
| TXT vectors | 1 |
| Embedding dimensions | 384 |
| Stored embeddings | 49 |

Also reran the test to confirm that the existing Chroma collection was reused instead of inserting duplicate documents.

## Key takeaway

Today, I connected document loading and embedding generation to a persistent Chroma vector database. I also implemented semantic retrieval, experimented with different retrieval strategies and verified that KotobaAI could retrieve relevant Japanese-learning information along with its original source and page metadata.