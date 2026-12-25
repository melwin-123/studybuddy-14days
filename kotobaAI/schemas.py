
from pydantic import BaseModel, Field


class Flashcard(BaseModel):
    question: str = Field(description="A Japanese learning question")
    answer: str = Field(description="The correct answer")


class FlashcardSet(BaseModel):
    flashcards: list[Flashcard] = Field(
        min_length=5,
        max_length=5,
        description="Exactly five Japanese learning flashcards"
    )


class QuizQuestion(BaseModel):
    question: str = Field(description="A Japanese learning question")

    options: list[str] = Field(
        min_length=4,
        max_length=4,
        description="Exactly four answer options"
    )

    correct_option_index: int = Field(
        ge=0,
        le=3,
        description="Zero-based index of the correct option"
    )


class QuizSet(BaseModel):
    questions: list[QuizQuestion] = Field(
        min_length=3,
        max_length=3,
        description="Exactly three quiz questions"
    )
