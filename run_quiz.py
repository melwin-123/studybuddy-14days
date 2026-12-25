
from kotobaAI.chains import make_quiz

# Generate three questions
quiz = make_quiz("Hiragana")

score = 0
total = len(quiz.questions)

print("\n========== KOTOBAAI: HIRAGANA QUIZ ==========\n")

for index, question in enumerate(quiz.questions, start=1):

    print(f"\nQuestion {index}: {question.question}")

    # Display four options
    for option_index, option in enumerate(question.options):
        print(f"  {option_index}. {option}")

    # Validate the correct answer index
    assert 0 <= question.correct_option_index <= 3

    # Get user's answer
    while True:
        try:
            answer = int(input("\nEnter your answer (0-3): "))

            if 0 <= answer <= 3:
                break

            print("Please enter a number between 0 and 3.")

        except ValueError:
            print("Invalid input. Enter a number.")

    # Check answer
    if answer == question.correct_option_index:
        print("Correct! 🎉")
        score += 1
    else:
        print("Incorrect!")
        print(
            "Correct answer:",
            question.options[question.correct_option_index]
        )

# Final score
print("\n========== QUIZ RESULTS ==========")
print(f"Your score: {score}/{total}")
print(f"Percentage: {(score / total) * 100:.1f}%")
