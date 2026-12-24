from kotobaAI.chains import explain_chain


# This was used to test the chain mainly the explain_chain to see if it produces the explanation


input_data = {
    "topic": "Machine Learning",
    "level": "college"
}


response = explain_chain.invoke(input_data)


print("\n========== EXPLANATION ==========\n")
print(response)