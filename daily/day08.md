
# Day 08 – Load Documents and Summarise Them

## 1. Document Loading

Loaded three different types of Japanese learning materials.

| Document Type | Source | Documents Loaded |
|---|---|---:|
| PDF | japanese_intro.pdf | 18 |
| TXT | japanese_notes.txt | 1 |
| Web | Hiragana Wikipedia | 1 |

Successfully extracted document metadata, including source paths, page numbers, title and language.

## 2. Stuff Summarisation

Used the Stuff method to summarise the Hiragana Wikipedia page.

The summary covered:
- Introduction and history of Hiragana.
- The 46 basic Hiragana characters.
- Pronunciation and writing rules.
- Dakuten and handakuten.
- Small つ and its pronunciation.
- Hiragana usage in Japanese sentences.
- Useful Japanese examples and learning tips.

Execution time: 3.97 seconds.

## 3. Map-Reduce Summarisation

Used Map-Reduce to summarise the 18-page Japanese introduction PDF.

The process:
- Divided the PDF into 6 batches.
- Generated an intermediate summary for each batch.
- Combined the intermediate summaries using the Reduce step.

The final summary covered:
- Japanese learning approaches.
- Small つ and double consonants.
- Long vowel sounds.
- Katakana and borrowed words.
- Pronunciation rules and exceptions.
- Practical Japanese learning tips.

Execution time: 156.15 seconds.

## 4. Stuff vs Map-Reduce Comparison

| Feature | Stuff | Map-Reduce |
|---|---|---|
| Input | Web page | PDF |
| API requests | 1 | 7 |
| Execution time | 3.97 sec | 156.15 sec |
| Processing | One request | Multiple batches and a final reduction |
| Best suited for | Smaller documents | Larger documents |

### What I Learned

Stuff was significantly faster because it processed the web page in one request. Map-Reduce required multiple requests to process the PDF in batches and combine the results.

Both produced useful summaries, but their completeness cannot be fairly compared directly because they summarised different source materials.

## 5. Key Learning

- Learned to load PDF, TXT and web documents using LangChain.
- Understood document metadata and page-level loading.
- Implemented Stuff and Map-Reduce summarisation.
- Learned how Map and Reduce steps work together.
- Compared execution time and API usage.

**Conclusion:** Successfully implemented document loading and two different summarisation approaches in KotobaAI.
