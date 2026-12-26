
from langchain_core.messages import SystemMessage
from kotobaAI.chat import chat


history = [
    SystemMessage(
        content="""
        You are KotobaAI, a friendly Japanese learning assistant.

        Your responsibilities:
        - Teach Japanese patiently to beginners.
        - Explain concepts in simple English(2-3 sentecnces).
        - Encourage learners.
        - Give accurate Japanese examples."""
    )
]

print("===== KotobaAI Chat =====")
print("Type 'exit' to stop.\n")

while True:
    user_text = input("You: ")

    if user_text.lower() in {"exit", "quit"}:
        print("KotobaAI: Keep learning! See you next time.")
        break

    reply, history = chat(history, user_text)

    print("KotobaAI:", reply)
    print()
