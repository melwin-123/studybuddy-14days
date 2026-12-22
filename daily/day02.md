# Day 02 – Connecting KotobaAI to an LLM

## Objective

Connect KotobaAI to a Large Language Model using Groq and understand how system messages and temperature settings influence AI-generated responses.

## 1. LLM Integration

### Tools and Libraries
- Python
- LangChain
- LangChain-Groq
- Python-dotenv
- Groq API

### Implementation

- Created and activated a Python virtual environment.
- Installed the required Python dependencies.
- Configured Groq API credentials using environment variables.
- Created `kotobaAI/llm.py`.
- Implemented a reusable `get_llm()` function using LangChain's `ChatGroq`.
- Successfully connected KotobaAI to the Groq LLM.

## 2. System Message Experiment

Question used for all experiments:

"Explain what an AI Agent is in simple English."

I used three different system messages to observe how the LLM changes its response based on the given instructions.

### Experiment A – Patient Teacher

System message: Explain concepts slowly using simple English and beginner-friendly examples.

Observation:
- Both responses explained AI Agents in beginner-friendly language.
- Temperature 0 gave a more conversational explanation, including a virtual helper and smart speaker example.
- Temperature 1 used bullet points and provided multiple examples, including Siri and a cleaning robot.

### Experiment B – Strict Examiner

System message: Give precise, formal and direct answers. Avoid unnecessary explanations.

Observation:
- Both responses maintained a formal and technical tone.
- Temperature 0 provided a slightly more detailed explanation, mentioning rule-based actions and adaptive learning.
- Temperature 1 gave a shorter explanation focused on perception, decision-making and achieving goals.

### Experiment C – Cricket Friend

System message: Explain concepts using cricket examples in a friendly and entertaining way.

Observation:
- Both responses used cricket analogies to explain AI Agents.
- Temperature 0 compared an AI Agent to a cricket captain who observes the game and decides the next move.
- Temperature 1 compared an AI Agent to a cricket player who makes decisions based on the match situation.

## 3. Temperature Experiment

I tested all three system messages using two temperature settings.

| Temperature | Purpose |
|---|---|
| 0 | More predictable and consistent responses |
| 1 | More varied and creative responses |

### Overall Observations

1. Temperature 0 generally produced more structured and predictable explanations.
2. Temperature 1 introduced variations in wording, examples and response structure.
3. The difference was especially noticeable in the Patient Teacher responses.
4. The Strict Examiner responses remained relatively concise at both settings.
5. Both Cricket Friend responses successfully followed the cricket-based instruction.

Conclusion: Temperature influences the variation in generated responses, while the system message helps determine the style and personality of the LLM.

## 4. Key Learnings

1. Learned how to connect a Python application to Groq using LangChain.
2. Understood how system messages influence LLM behaviour.
3. Explored prompt engineering using different teaching personalities.
4. Experimented with temperature settings 0 and 1.
5. Observed how the same question can produce different explanations.
6. Learned to create reusable LLM configuration functions.
7. Understood how environment variables help protect API credentials.

## 5. Project Progress – KotobaAI

Successfully established the LLM connection for KotobaAI.

Project Goal:

KotobaAI is a Japanese Learning AI Agent designed to teach Japanese from absolute beginner level through JLPT N4.

Planned features include:

- Hiragana and Katakana learning.
- Japanese vocabulary and Kanji explanations.
- Grammar lessons.
- Interactive quizzes and answer evaluation.
- Learning support using reference documents.
- Conversational memory.

## 6. Next Steps

- Develop a reusable conversation module.
- Explore chat history and conversational memory.
- Begin implementing Japanese tutoring functionality.