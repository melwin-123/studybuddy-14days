 # Day 11 – Retrieval-Augmented Generation (RAG)

## What I Learned

### 1. Closed-Book vs Open-Book LLM

- **Closed-Book LLM:** Generates answers using the knowledge it learned during training. It does not automatically refer to external documents while answering.
- **Open-Book LLM:** Can refer to external information or documents to find relevant information before generating an answer.

### 2. What is RAG?

Retrieval-Augmented Generation (RAG) is a technique that connects an LLM with an external knowledge source.

Instead of depending only on the model's training knowledge, RAG retrieves relevant information from documents and provides it as context to the LLM. This helps generate more accurate and context-specific answers.

### 3. Three Main Steps of RAG

1. **Retrieve:** The user's question is converted into a search query, and the retriever finds relevant document chunks from the vector database.
2. **Augment:** The retrieved document content is added to the prompt as context along with the user's question.
3. **Generate:** The LLM uses the supplied context to generate an answer.

### 4. Grounding

Grounding means making the LLM base its response on the information provided by a trusted source.

In KotobaAI, I added instructions to answer only from the retrieved Japanese learning documents. If the required information is unavailable, the model should respond:

"I don't know based on the provided notes."

This helps reduce unsupported answers and hallucinations.

## What I Implemented

### 1. Created the RAG Chain

- Created a new file named `rag.py`.
- Implemented a RAG chain using LangChain components such as `ChatPromptTemplate`, `RunnablePassthrough`, and `StrOutputParser`.
- Connected the RAG chain to the existing Chroma vector database through a retriever.
- Used the retriever to fetch the four most relevant document chunks for a question.

### 2. Context Preparation

- Created a `format_docs()` function to format retrieved document chunks.
- Included the source filename, page information, and document content in the context.
- Passed the formatted context and user's question to the LLM.

### 3. Answer Generation

- Designed a prompt that instructs the LLM to answer using only the supplied context.
- Added instructions to avoid inventing information or using outside knowledge.
- Configured the chain to return the question, retrieved documents, context, and generated answer.

### 4. Streamlit Integration

- Integrated the RAG chain into the existing KotobaAI Streamlit application.
- Added a new **Ask My Notes** option in the sidebar.
- Created a question input field where users can ask questions about their Japanese learning documents.
- Displayed the generated answer along with the retrieved source documents.
- Added an expandable section to view the source filename, page information, and retrieved content.

## Testing and Results

Tested the RAG chain with seven questions:

- **Five answerable questions:** Questions related to Japanese learning topics covered in the available documents.
- **Two unanswerable questions:** Questions about information not available in the knowledge base.

### Test Results

- All five answerable questions generated relevant answers based on the retrieved documents.
- Both unanswerable questions correctly returned: "I don't know based on the provided notes."
- Source filenames and page metadata were displayed along with the retrieved results.
- Tested the Ask My Notes functionality through the Streamlit interface.

**Result: All 7 tests passed successfully.**

## Key Takeaways

- Understood how RAG connects an LLM with an external knowledge base.
- Learned how retrieval, context augmentation, and generation work together.
- Understood the importance of grounding responses in trusted documents.
- Implemented document-based question answering in KotobaAI.
- Improved the reliability of the application by instructing the model not to answer questions when supporting information is unavailable.

## Day 11 Outcome

Successfully implemented a Retrieval-Augmented Generation (RAG) pipeline in KotobaAI and integrated it into Streamlit. The application can now retrieve relevant information from Japanese learning documents, generate context-based answers, and identify questions that cannot be answered using the available notes. 