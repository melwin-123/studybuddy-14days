from kotobaAI.chains import make_quiz

result = make_quiz("Japanese particles は, へ, and を")

print("\n========== JAPANESE QUIZ ==========\n")

for index, question in enumerate(result.questions, start=1):

    print(f"{index}. {question.question}")

    for option_index, option in enumerate(question.options):
        print(f"   {option_index}. {option}")

    print("Correct option index:", question.correct_option_index)

    assert 0 <= question.correct_option_index <= 3

    print()