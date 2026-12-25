from kotobaAI.chains import make_flashcards

result = make_flashcards("Hiragana")

print("\n========== JAPANESE FLASHCARDS ==========\n")

for index, card in enumerate(result.flashcards, start=1):
    print(f"{index}. Question: {card.question}")
    print(f"   Answer: {card.answer}")
    print()