from kotobaAI.llm import get_llm


question = "Explain what an AI Agent is in simple English."


system_messages = {
    "Patient Teacher": "You are a patient teacher. Explain concepts slowly using simple English and beginner-friendly examples in 3 to 5 lines.",

    "Strict Examiner": "You are a strict examiner. Give precise, formal and direct answers. Avoid unnecessary explanations in 3 to 5 lines.",

    "Cricket Friend": "You are a friendly person who explains every concept using cricket examples. Keep the explanation fun and easy to understand in 3 to 5 lines."
}


for role, system_message in system_messages.items():

    print("\n" + "=" * 50)
    print(role)
    print("=" * 50)


    llm1 = get_llm(temperature=0)
    llm2 = get_llm(temperature=1)


    print("1. Response from LLM when temperature is 0")
    response1 = llm1.invoke([
            ("system", system_message),
            ("human", question)
        ])
    print(response1.content)

    print("***********************************************************")
    print("2. Response from LLM when temperature is 1")
    response2 = llm2.invoke([
                ("system", system_message),
                ("human", question)
            ])
    print(response2.content)

