# Day 6 – A Chatbot That Remembers

## Topic: Building a Chatbot That Remembers

### What I learned

- LLMs are stateless by default and don't automatically remember previous conversations.
- Conversation history allows an LLM to use earlier messages as context.
- History is maintained using HumanMessage and AIMessage objects.
- Every new request sends the available conversation history to the LLM.
- Long conversations increase token usage and can exceed context limits.
- Trimming helps control the amount of history sent to the model.

### What I implemented

- Created `kotobaAI/chat.py`.
- Built a terminal-based chatbot with conversation history.
- Added a system message to define KotobaAI's personality.
- Implemented a `chat(history, user_text)` function.
- Added a trimming rule to preserve the system message and the latest four messages.

### Experiment 1: Without trimming

I introduced myself as Melwin and later asked KotobaAI for my name after discussing unrelated topics.

**Observation:** KotobaAI successfully remembered my name because the earlier conversation messages remained in the history.

### Experiment 2: With trimming

I enabled the trimming rule:

```python
history = [history[0]] + history[-4:]
```

I repeated the conversation and asked for my name after several unrelated exchanges.

**Observation:** KotobaAI initially remembered my name but eventually forgot it because the original introduction was removed from the conversation history.

### Key takeaways

1. Conversation history provides short-term memory to an LLM.
2. History must be sent with every request because the LLM does not automatically retain previous conversations.
3. Trimming controls token usage but can remove important earlier context.
4. The current implementation stores history temporarily in Python memory (RAM). It does not persist after the program exits.

