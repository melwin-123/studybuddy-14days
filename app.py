
import streamlit as st
from kotobaAI.rag import create_rag_chain
from kotobaAI.kb import build_index, get_retriever
from kotobaAI.loaders import load_all

from langchain_core.messages import (
    HumanMessage,
    AIMessage,
    SystemMessage
)

from kotobaAI.chat import chat
from kotobaAI.chains import (
    study_chain,
    make_flashcards,
    map_reduce_summarise
)

from kotobaAI.loaders import load_all
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Initialize RAG chain only once
@st.cache_resource
def get_rag_chain():

    docs = load_all("data")

    vector_store = build_index(docs)

    retriever = get_retriever(
        vector_store,
        k=4
    )

    return create_rag_chain(retriever)


rag_chain = get_rag_chain()

# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="KotobaAI",
    page_icon="🇯🇵",
    layout="wide"
)

st.title("🇯🇵 KotobaAI")
st.caption("Your Japanese Learning Assistant")


# ---------------------------------
# DAY 6 PERSONA
# ---------------------------------

SYSTEM_PROMPT = """
You are KotobaAI, a friendly Japanese learning assistant.

Your responsibilities:
- Teach Japanese patiently to beginners.
- Explain concepts in simple English.
- Encourage learners.
- Give accurate Japanese examples.
 - Ask a check-your-understanding question
   at the end of explanations."""
# - Stay focused on Japanese learning.



# ---------------------------------
# SESSION STATE INITIALIZATION
# ---------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat_history" not in st.session_state:
    st.session_state.chat_history = [
        SystemMessage(content=SYSTEM_PROMPT)
    ]

if "explanation" not in st.session_state:
    st.session_state.explanation = None

if "flashcards" not in st.session_state:
    st.session_state.flashcards = None

if "document_summary" not in st.session_state:
    st.session_state.document_summary = None


# ---------------------------------
# SIDEBAR
# ---------------------------------

st.sidebar.title("📚 Learning Modes")

st.sidebar.write("Choose a Japanese learning activity.")

topic = st.sidebar.text_input(
    "Enter a Japanese topic",
    placeholder="Example: Hiragana, Particles, Kanji"
)

level = st.sidebar.selectbox(
    "Learning Level",
    ["School", "College", "Professional"]
)

explain_button = st.sidebar.button(
    "📖 Explain",
    use_container_width=True
)

flashcard_button = st.sidebar.button(
    "🗂️ Flashcards",
    use_container_width=True
)

summarise_button = st.sidebar.button(
    "📄 Summarise My Notes",
    use_container_width=True
)

ask_notes_button = st.sidebar.button(
    "📚 Ask My Notes",
    use_container_width=True
)


# ---------------------------------
# EXPLAIN MODE
# ---------------------------------

if explain_button:

    if topic.strip():

        try:
            with st.spinner("Preparing your explanation..."):

                st.session_state.explanation = study_chain.invoke({
                    "topic": topic,
                    "level": level
                })

                st.session_state.flashcards = None

        except Exception as e:
            st.error(f"Explanation failed: {e}")

    else:
        st.sidebar.warning("Please enter a topic first.")


# ---------------------------------
# FLASHCARDS MODE
# ---------------------------------

if flashcard_button:

    if topic.strip():

        try:
            with st.spinner("Creating your flashcards..."):

                st.session_state.flashcards = make_flashcards(topic)

                st.session_state.explanation = None

        except Exception as e:
            st.error(f"Flashcard generation failed: {e}")

    else:
        st.sidebar.warning("Please enter a topic first.")



# ---------------------------------
# DOCUMENT SUMMARISATION MODE
# ---------------------------------

if summarise_button:

    try:
        with st.spinner("Loading your study materials..."):

            documents = load_all("data")

        if documents:

            # Split documents into smaller chunks
            splitter = RecursiveCharacterTextSplitter(
                chunk_size=1000,
                chunk_overlap=150
            )

            chunks = splitter.split_documents(documents)

        
            # Map-Reduce summarisation
            with st.spinner("Summarising your notes..."):

                st.session_state.document_summary = map_reduce_summarise(chunks)

                st.session_state.explanation = None
                st.session_state.flashcards = None

        else:
            st.warning("No PDF or TXT documents found in data folder.")

    except Exception as e:
        st.error(f"Summarisation failed: {e}")

# ---------------------------------
# DISPLAY EXPLANATION
# ---------------------------------

if st.session_state.explanation:

    st.subheader("📖 Study Notes")

    st.markdown(st.session_state.explanation)

    st.divider()


# ---------------------------------
# DISPLAY FLASHCARDS
# ---------------------------------

if st.session_state.flashcards:

    st.subheader("🗂️ Japanese Flashcards")

    for index, card in enumerate(
        st.session_state.flashcards.flashcards,
        start=1
    ):

        with st.expander(f"Flashcard {index}: {card.question}"):

            st.write("**Question:**")
            st.write(card.question)

            st.write("**Answer:**")
            st.success(card.answer)

    st.divider()

# ---------------------------------
# DISPLAY DOCUMENT SUMMARY
# ---------------------------------

if st.session_state.document_summary:

    st.subheader("📄 Summary of Your Study Materials")

    st.markdown(st.session_state.document_summary)

    st.divider()

# ---------------------------------
# ASK MY NOTES MODE (RAG)
# ---------------------------------

if ask_notes_button:

    st.session_state.ask_notes_mode = True

if "ask_notes_mode" not in st.session_state:
    st.session_state.ask_notes_mode = False


if st.session_state.ask_notes_mode:

    st.subheader("📚 Ask My Notes")

    st.write(
        "Ask questions based on your Japanese learning documents."
    )

    question = st.text_input(
        "Enter your question",
        placeholder="Example: What are the two kana scripts?"
    )

    if st.button("🔍 Find Answer"):

        if question.strip():

            try:
                with st.spinner("Searching your notes..."):

                    result = rag_chain.invoke({
                        "question": question
                    })

                st.markdown("### Answer")
                st.write(result["answer"])

                st.markdown("### 📄 Sources")

                with st.expander("View retrieved sources"):

                    for index, doc in enumerate(
                        result["retrieved_docs"],
                        start=1
                    ):

                        source = doc.metadata.get(
                            "source", "Unknown source"
                        )

                        page = doc.metadata.get(
                            "page", "Not available"
                        )

                        st.write(f"**Source {index}**")
         
                        st.write(f"File: {source}")
                        st.write(f"Page: {page}")
                        st.write(doc.page_content)
                        st.divider()

            except Exception as e:
                st.error(f"RAG failed: {e}")

        else:
            st.warning("Please enter a question.")

# ---------------------------------
# CHAT MODE
# ---------------------------------

st.subheader("💬 Chat with KotobaAI")

# Display previous conversation
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])


# Accept user input
if prompt := st.chat_input("Ask me anything about Japanese..."):

    # Display user message
    with st.chat_message("user"):
        st.write(prompt)

    # Store user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    # Get AI response using Day 6 chatbot
    try:

        with st.chat_message("assistant"):

            with st.spinner("KotobaAI is thinking..."):

                reply, updated_history = chat(
                    st.session_state.chat_history,
                    prompt
                )

                # Preserve updated LangChain history
                st.session_state.chat_history = updated_history

            st.write(reply)

        # Store assistant response
        st.session_state.messages.append({
            "role": "assistant",
            "content": reply
        })

    except Exception as e:

        st.error(f"Chat failed: {e}")
