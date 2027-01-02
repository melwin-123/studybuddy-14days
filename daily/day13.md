# Day 13 – Building My First AI Agent in n8n

## What I learned

Today I explored the difference between a Basic LLM Chain and an AI Agent.

- **Basic LLM Chain:** Follows a predefined sequence of steps.
- **AI Agent:** Uses the language model to decide which tools to call based on the user's request.

## KotobaAI Agent Components

- **Chat Trigger:** Receives messages from the user.
- **Groq Chat Model:** Acts as the agent's brain.
- **Simple Memory:** Maintains conversation context with a window length of 5.
- **Wikipedia:** Retrieves factual information.
- **Calculator:** Performs mathematical calculations.

## System Message

Customised the agent with a Japanese-learning persona. It provides beginner-friendly explanations, remembers relevant context, uses tools when needed, and ends responses with a check-your-understanding question.

## Testing

1. Introduced my Japanese learning goal – JLPT N4.
2. Asked a factual question to test Wikipedia.
3. Asked a mathematical question to test Calculator. Verified that the Calculator tool was called.
4. Asked the agent to recall my earlier learning goal to test Simple Memory.

## Key Takeaway

Unlike a fixed workflow, an AI Agent can decide which available tool to use depending on the user's question.

**Project:** KotobaAI v0.3