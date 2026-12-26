# Day 5 – Structured Output: Flashcards and Quizzes

## 🎯 Objective

Generate structured Japanese learning flashcards and multiple-choice quizzes using Pydantic and LangChain.

## 🧱 What I Built

### 1. Pydantic Schemas

Created `kotobaAI/schemas.py` with four models:

- `Flashcard` – stores a question and answer.
- `FlashcardSet` – validates exactly five flashcards.
- `QuizQuestion` – stores a question, four options, and the correct answer index.
- `QuizSet` – validates exactly three quiz questions.

### 2. Structured Output Chains

Added two functions to `kotobaAI/chains.py`:

- `make_flashcards(topic)` – generates five Japanese learning flashcards.
- `make_quiz(topic)` – generates three multiple-choice questions.

Used LangChain's `with_structured_output()` to generate responses that follow the Pydantic schemas.

### 3. Randomized Quiz Options

During testing, I noticed that the correct answer frequently appeared at option index 0.

Improved the quiz generation logic by:

- Saving the correct answer before shuffling.
- Randomly shuffling the four options.
- Updating `correct_option_index` after shuffling.

This makes the correct answer position less predictable.

### 4. Terminal-Based Quiz

Created `run_quiz.py` to:

- Display questions and answer options.
- Accept answers from the user.
- Validate user input.
- Check answers automatically.
- Calculate the final score and percentage.

**Final test result: 3/3 – 100%**

## 🔍 Testing Observation

During repeated testing, I noticed that the model generated the same three basic Hiragana questions across multiple runs.

The answers were correct, but the questions lacked variety.

This helped me understand an important point: **structured output validation ensures the response follows a format, but it does not guarantee question diversity or factual accuracy.**

Improving question variety and preventing repeated questions will be a future improvement.

## 📚 What I Learned

- How Pydantic schemas define structured AI output.
- How to use LangChain's `with_structured_output()`.
- How to generate flashcards and multiple-choice quizzes.
- How to shuffle answer options while maintaining the correct answer mapping.
- How to validate terminal input and calculate quiz scores.
- Why structured output still needs testing and evaluation.

## 🚀 Project Progress

KotobaAI can now generate structured Japanese learning flashcards and multiple-choice quizzes.

These features are important building blocks for the Japanese Learning Agent.