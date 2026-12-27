
from langchain_core.messages import HumanMessage
from kotobaAI.llm import get_llm

llm = get_llm()


def chat(history, user_text):

    
    history.append(HumanMessage(content=user_text))

    
    reply = llm.invoke(history)

    
    history.append(reply)

    
    history = [history[0]] + history[-10 :]

    return reply.content, history
