# Day 09 – Text Splitting and Embeddings

## 1. Document Chunking

Loaded 19 documents and tested three different chunk sizes using `RecursiveCharacterTextSplitter`.

| Chunk Size | Chunk Overlap | Number of Chunks |
|---|---:|---:|
| 300 | 200 | 345 |
| 1000 | 200 | 49 |
| 2000 | 200 | 27 |

**Chosen configuration:** 1000 characters with 200-character overlap.

Reason: It provides a good balance between preserving context and creating manageable chunks for document retrieval.

## 2. Text Embeddings

Used the Hugging Face model `sentence-transformers/all-MiniLM-L6-v2` to generate embeddings locally.

- Sentences tested: 6
- Embeddings generated: 6
- Embedding dimensions: 384
- Execution device: CPU

## 3. Cosine Similarity Results

The following six sentences were used for the embedding experiment.

1. **Sentence 1:** Hiragana is one of the Japanese writing systems.
2. **Sentence 2:** Japanese learners use Hiragana to read and write Japanese.
3. **Sentence 3:** Hiragana contains 46 basic characters.
4. **Sentence 4:** Football is played between two teams.
5. **Sentence 5:** Cooking requires ingredients and proper preparation.
6. **Sentence 6:** The solar system contains planets and the Sun.

### Similarity Comparison

| Sentence Pair | Compared Sentences | Similarity |
|---|---|---:|
| 1 vs 2 | Hiragana writing system ↔ Japanese learners using Hiragana | 0.8192 |
| 1 vs 3 | Hiragana writing system ↔ 46 basic Hiragana characters | 0.6733 |
| 1 vs 4 | Hiragana ↔ Football | -0.0168 |
| 1 vs 5 | Hiragana ↔ Cooking | 0.0757 |
| 1 vs 6 | Hiragana ↔ Solar system | 0.0956 |
| 2 vs 3 | Japanese learners using Hiragana ↔ 46 basic Hiragana characters | 0.5587 |
| 2 vs 4 | Japanese learners using Hiragana ↔ Football | -0.0366 |
| 2 vs 5 | Japanese learners using Hiragana ↔ Cooking | 0.1219 |
| 2 vs 6 | Japanese learners using Hiragana ↔ Solar system | 0.0449 |
| 3 vs 4 | 46 basic Hiragana characters ↔ Football | -0.0256 |
| 3 vs 5 | 46 basic Hiragana characters ↔ Cooking | 0.0395 |
| 3 vs 6 | 46 basic Hiragana characters ↔ Solar system | 0.0556 |
| 4 vs 5 | Football ↔ Cooking | -0.0020 |
| 4 vs 6 | Football ↔ Solar system | -0.0423 |
| 5 vs 6 | Cooking ↔ Solar system | 0.0103 |

**Observation:** The highest similarity was 0.8192 between the two sentences about Hiragana. The highest score among unrelated pairs was 0.1219 between Japanese learners using Hiragana and cooking.

## 4. Interesting Observation

Sentence 2 (about Japanese learners using Hiragana) and Sentence 5 (about cooking) had the highest similarity among unrelated pairs, with a score of 0.1219.

The three Japanese-related sentences had considerably higher similarity scores than unrelated sentences.

## 5. Project Implementation

Created `kotobaAI/kb.py` with:

- `split_docs(docs)` – splits documents into chunks.
- `get_embeddings()` – initializes the Hugging Face embedding model.

Tested both functions successfully using `test_kb.py`.

## 6. What I Learned

- Why document chunking is important for retrieval.
- How chunk size and overlap affect the number of chunks.
- How embeddings represent text as numerical vectors.
- How cosine similarity measures semantic similarity.
- How to generate local embeddings using Hugging Face.

**Day 09 completed: Document splitting and embeddings implemented and tested in KotobaAI.**