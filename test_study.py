from kotobaAI.chains import study_chain

# This was used to test the study_chain to see if it produces 3 revesion points

input_data = {
    "topic": "Machine Learning",
    "level": "college"
}


response = study_chain.invoke(input_data)


print("\n========== STUDY NOTES ==========\n")
print(response)