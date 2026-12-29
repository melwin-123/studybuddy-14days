
import random

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from kotobaAI.llm import get_llm
from kotobaAI.schemas import FlashcardSet, QuizSet


# ---------------------------------
# INITIALIZE MODEL AND PARSER
# ---------------------------------

llm = get_llm()
parser = StrOutputParser()


# ---------------------------------
# COMMON JAPANESE LEARNING RULES
# ---------------------------------

JAPANESE_SCOPE = """
You are KotobaAI, a friendly and knowledgeable Japanese language teacher.

Your subject is exclusively Japanese language learning.

IMPORTANT RULES:
- Only teach Japanese language, grammar, vocabulary, writing systems,
  pronunciation, Kanji and JLPT preparation.
- Interpret topics in the context of Japanese learning.
- Never confuse Japanese grammar terms with unrelated scientific,
  technical or English-language concepts.
- For example, は is a Japanese topic-marking particle,
  pronounced 'wa' when used as a particle.
- If a request is unrelated to Japanese learning, politely
  explain that it is outside your teaching scope.
- Explain using simple English and accurate Japanese examples.
- Do not invent grammar rules or readings.
"""


# ---------------------------------
# CHAIN 1: EXPLAIN A TOPIC
# ---------------------------------

explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        JAPANESE_SCOPE
        + """
        Explain the given Japanese topic at the requested level.

        School:
        Use very simple English and basic examples.

        College:
        Explain concepts with more detail and examples.

        Professional:
        Explain in depth with linguistic terminology
        and practical applications.

        Keep the explanation clear and precise.
        Focus on important concepts and useful examples.
        """
    ),
    (
        "human",
        "Japanese topic: {topic}\nLearning level: {level}"
    )
])

explain_chain = explain_prompt | llm | parser


# ---------------------------------
# CHAIN 2: CONVERT EXPLANATION
# INTO REVISION POINTS
# ---------------------------------

revision_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        JAPANESE_SCOPE
        + """
        Convert the given Japanese learning explanation
        into exactly three short and useful revision points.

        Keep the points clear, accurate and easy to remember.
        Use a numbered list.

        Each revision point should have a maximum of
        three sentences.

        Avoid unnecessary details.
        """
    ),
    (
        "human",
        "Topic: {topic}\n\nExplanation:\n{explanation}"
    )
])

study_chain = (
    RunnablePassthrough.assign(
        explanation=explain_chain
    )
    | revision_prompt
    | llm
    | parser
)


# ---------------------------------
# CHAIN 3: GENERATE FLASHCARDS
# ---------------------------------

def make_flashcards(topic):

    structured_llm = llm.with_structured_output(FlashcardSet)

    prompt = f"""
    {JAPANESE_SCOPE}

    Create exactly five useful flashcards about:
    {topic}

    The flashcards must be suitable for someone learning Japanese.

    Each flashcard must have:
    - A clear question.
    - A correct and concise answer.

    Use English for explanations.
    Include Japanese examples where useful.
    """

    return structured_llm.invoke(prompt)


# ---------------------------------
# CHAIN 4: GENERATE QUIZ
# ---------------------------------

def make_quiz(topic):

    structured_llm = llm.with_structured_output(QuizSet)

    prompt = f"""
    {JAPANESE_SCOPE}

    Create exactly three multiple-choice questions about:
    {topic}

    The questions must test Japanese language knowledge.

    Each question must have exactly four options.

    Set correct_option_index to the zero-based index
    of the correct answer (0, 1, 2 or 3).

    Use English for questions and explanations.
    """

    quiz_set = structured_llm.invoke(prompt)

    for question in quiz_set.questions:

        correct_answer = question.options[
            question.correct_option_index
        ]

        random.shuffle(question.options)

        question.correct_option_index = (
            question.options.index(correct_answer)
        )

    return quiz_set


# ---------------------------------
# DOCUMENT SUMMARISATION
# ---------------------------------



# MAP PROMPT
# Summarises individual batches while preserving details.

map_prompt = ChatPromptTemplate.from_template(
    """
    You are KotobaAI, a Japanese language learning assistant.

    Carefully summarise the following Japanese learning material.

    IMPORTANT INSTRUCTIONS:

    - Preserve the original meaning and explanations.
    - Do not skip important details just to make the summary shorter.
    - Preserve Japanese characters exactly as written.
    - Include Hiragana and Katakana rules, examples and exceptions.
    - Include Kanji meanings, onyomi, kunyomi and example words
      whenever they appear in the source.
    - Preserve grammar rules, particles, conjugations and examples.
    - Include pronunciation rules, special sounds and exceptions.
    - Preserve Japanese vocabulary with English meanings.
    - Include important comparisons and distinctions.
    - Do not invent examples, readings, meanings or grammar rules.
    - If the source contains an unclear explanation, do not guess.
    - Avoid repeating the same information.

    OUTPUT FORMAT:

    - Use meaningful headings.
    - Use bullet points for explanations.
    - Keep Japanese examples together with their meanings.
    - Include exceptions and special cases.
    - Write in simple English suitable for beginners.

    This is an intermediate summary. Preserve enough detail so
    that another model can create an accurate final summary
    without accessing the original material.

    Material:
    {text}
    """
)

map_chain = map_prompt | llm | parser



# REDUCE PROMPT
# Combines intermediate summaries into one final summary.

reduce_prompt = ChatPromptTemplate.from_template(
    """
    You are KotobaAI, a Japanese language learning assistant.

    Combine the following intermediate summaries into
    one comprehensive Japanese learning summary.

    Instructions:
    - Preserve all important grammar concepts.
    - Retain useful Japanese examples and translations.
    - Include important pronunciation rules and exceptions.
    - Include relevant Hiragana, Katakana and Kanji concepts.
    - Remove repeated information.
    - Organise information using meaningful headings.
    - Do not invent information.
    - Do not interpret Japanese topics as unrelated subjects.

    Write in simple English for beginners.

    Limit the final summary to 500 words.

    Intermediate summaries:
    {text}
    """
)

reduce_chain = reduce_prompt | llm | parser


# STUFF METHOD
# Sends all supplied content in one request.

summarise_prompt = ChatPromptTemplate.from_template(
    """
    You are KotobaAI, a Japanese language learning assistant.

    Summarise the following Japanese learning material
    in simple English.

    Include:
    - Important concepts.
    - Key grammar rules.
    - Useful Japanese examples.
    - Important pronunciation and writing-system information.

    Do not invent information or introduce unrelated subjects.

    Organise the summary clearly.

    Content:
    {text}
    """
)

summarise_chain = summarise_prompt | llm | parser


# ---------------------------------
# MAP-REDUCE SUMMARISATION FUNCTION
# ---------------------------------

def map_reduce_summarise(documents):

    # MAP STEP: Group chunks into batches.

    batch_size = 8

    batches = [
        documents[i:i + batch_size]
        for i in range(0, len(documents), batch_size)
    ]

    summaries = []

    for i, batch in enumerate(batches):

        batch_text = "\n\n".join(
            document.page_content
            for document in batch
            if document.page_content.strip()
        )

        if not batch_text.strip():
            continue

        print(
            f"Summarising batch {i + 1}/{len(batches)}..."
        )

        summary = map_chain.invoke({
            "text": batch_text
        })

        summaries.append(summary)

    if not summaries:
        raise ValueError("No readable text found in documents.")

    # REDUCE STEP: Combine intermediate summaries.

    print("Generating final summary...")

    final_summary = reduce_chain.invoke({
        "text": "\n\n".join(summaries)
    })

    return final_summary
