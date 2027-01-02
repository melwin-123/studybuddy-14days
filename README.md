# StudyBuddy : KotobaAI – Japanese Learning Agent

An AI-powered Japanese learning assistant built using Python, LangChain, and Groq.

KotobaAI is my project for the 14 Days of AI Agents Challenge by Codebasics.

The goal is to build an interactive AI learning companion that helps learners study Japanese through explanations, conversations, flashcards, and quizzes.

## ✨ Features

- 💬  AI Chatbot: Chat with a friendly Japanese learning assistant.
- 📖  Topic Explanations: Generate explanations and revision notes.
- 🗂️  Flashcards: Generate structured flashcards for Japanese topics.
- 📝  Quiz Generation: Generate multiple-choice Japanese learning questions.
- 🧠  Conversation Memory: Maintain recent conversation history.
- 🌐  Streamlit UI: Interact with KotobaAI through a web application.

## 🖥️ Application Preview

Here is a preview of the KotobaAI application:

![KotobaAI Streamlit Application](screenshots/kotobaai.png)

## 📚 Learning Journey – 14 Days of AI Agents

### Day 01 – Introduction to AI, ML, DL and GenAI
Explored the fundamentals of Artificial Intelligence, Machine Learning, Deep Learning, and Generative AI.

### Day 02 – Connecting KotobaAI to an LLM
Set up Groq and LangChain to connect the project to a Large Language Model.

### Day 03 – LLM Model Comparison
Compared different cloud-based LLMs and explored their response quality, speed, and behaviour.

### Day 04 – Prompt Templates and My First Chains
Created prompt templates and built reusable LangChain workflows using LCEL.

### Day 05 – Structured Output: Flashcards and Quizzes
Used Pydantic schemas and structured output to generate flashcards and multiple-choice quizzes.

### Day 06 – A Chatbot That Remembers
Implemented conversational history and a system persona to make KotobaAI behave like a Japanese learning assistant.

### Day 07 – Mini Project: Streamlit Web Application
Integrated the chatbot, explanation chain, and flashcard generator into an interactive Streamlit application.

### Day 08 - Document Loading & Summarisation
Loaded PDF, TXT, and web documents using LangChain, extracted metadata, and implemented and compared Stuff and Map-Reduce summarisation techniques in KotobaAI.

### Day 09 - Text Splitting and Embeddings
Implemented document chunking using RecursiveCharacterTextSplitter, experimented with different chunk sizes and overlaps, generated 384-dimensional embeddings using Hugging Face's all-MiniLM-L6-v2 model, and explored semantic similarity using cosine similarity.

### Day 10 - Vector Databases and Semantic Search
Implemented a persistent Chroma vector database in KotobaAI, generated document embeddings, experimented with similarity and MMR retrieval using different k values, and tested semantic search with five Japanese-learning questions.

### Day 11 - Build a RAG ChatBot wiht sources
Successfully implemented a Retrieval-Augmented Generation (RAG) pipeline in KotobaAI and integrated it into Streamlit. The application can now retrieve relevant information from Japanese learning documents, generate context-based answers, and identify questions that cannot be answered using the available notes.

### Day 12 - Introduction to n8n
Explored n8n and built my first AI-powered visual workflow using Manual Trigger, HTTP Request, Edit Fields, and Basic LLM Chain, integrating Wikipedia API data with Groq to generate Japanese learning points.

### Day 13 - Building My First AI Agent in n8n
Built KotobaAI v0.3, an AI Agent in n8n using Groq Chat Model, Simple Memory, Wikipedia and Calculator tools. Tested automatic tool selection and conversational memory.

### Day 14 - Building a Production-Grade RAG System in n8n Using NVIDIA NIMs


## 🛠️ Tech Stack

- Python
- LangChain
- Groq
- Hugging Face Sentence Transformers
- Chroma Vector Database
- Pydantic
- Streamlit
- Git & GitHub

## 🚀 Run Locally

1. Clone the repository

```bash
git clone https://github.com/melwin-123/studybuddy-14days.git
cd studybuddy-14days
```

2. Create and activate a virtual environment

```bash
python -m venv .venv
.venv\Scripts\activate
```

3. Install dependencies

```bash
pip install -r requirements.txt
```

4. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL2=your_groq_model_name
```

5. Run the application

```bash
streamlit run app.py
```

## 🎯 Project Goal

Build a Japanese learning AI agent from the ground up while exploring LLMs, prompt engineering, structured outputs, conversational memory, and AI agent development.

This is an ongoing learning project, and there is more to come!

---

Built with ❤️ while learning AI Agents