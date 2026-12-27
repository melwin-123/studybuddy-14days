# Day 7 – Mini Project: StudyBuddy Web App With Streamlit

## Goal
Build a web application for KotobaAI using Streamlit and integrate the features developed in previous days.

## 1. What is Streamlit?
Streamlit is a Python framework used to create interactive web applications without writing HTML, CSS, or JavaScript.

Run the application:
```bash
streamlit run app.py
```

## 2. Main Features Implemented

- **Chat:** Integrated the Day 6 chatbot with conversation history and system persona.
- **Explain:** Connected the `study_chain` from Day 4 to generate explanations and three revision points.
- **Flashcards:** Integrated the `make_flashcards()` function from Day 5 to generate five structured flashcards.
- **Sidebar:** Added topic input, learning-level selection, and buttons for different learning modes.

## 3. Important Streamlit Concepts

| Concept | Purpose |
|---|---|
| `st.title()` | Displays the application title |
| `st.sidebar` | Creates a sidebar |
| `st.text_input()` | Accepts user input |
| `st.button()` | Creates clickable buttons |
| `st.session_state` | Maintains data across reruns |
| `st.chat_input()` | Accepts chat messages |
| `st.chat_message()` | Displays chat messages |
| `st.expander()` | Creates collapsible sections |
| `st.spinner()` | Displays a loading indicator |
| `st.error()` | Displays error messages |

## 4. Understanding Session State

Streamlit reruns the Python script whenever users interact with the application.

`st.session_state` helps preserve variables across these reruns.

In KotobaAI, it stores:
- Chat messages
- LangChain conversation history
- Generated explanations
- Generated flashcards

## 5. Project Integration

```text
Streamlit UI
     |
     +---- Chat --------> chat.py
     |
     +---- Explain -----> study_chain
     |
     +---- Flashcards --> make_flashcards()
                              |
                              v
                           Groq LLM
```

## 6. What I Learned

- Building a web interface using Streamlit.
- Managing application data using session state.
- Integrating LangChain chains into a web application.
- Connecting chatbot history with the UI.
- Displaying structured AI-generated content.
- Handling loading states and errors.

## 7. Outcome

Successfully integrated the chatbot, explanation chain, and flashcard generator into one interactive Streamlit application.

Key takeaway: Learned how to convert individual AI components into a usable web application.