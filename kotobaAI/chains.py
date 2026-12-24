
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from kotobaAI.llm import get_llm


# Initialize the model and parser
llm = get_llm()
parser = StrOutputParser()


# CHAIN 1: Explain a topic
explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are a knowledgeable AI teacher.
        Explain the given topic at the requested learning level.

        School: Use very simple English and basic examples.
        College: Explain concepts with technical details and examples.
        Professional: Explain in depth using industry terminology
        and practical applications.

        Keep the explanation between 150 and 200 words.
        Focus on the most important concepts and examples."""
    ),
    (
        "human",
        "Topic: {topic}\nLearning level: {level}"
    )
])

explain_chain = explain_prompt | llm | parser


# CHAIN 2: Convert explanation into revision points
revision_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are a study assistant.
        Read the given explanation and convert it into exactly
        three short and useful revision points.

        Keep the points clear, accurate and easy to remember.
        Use a numbered list.
        
        Keep each revision point to a maximum of two sentences.
        Avoid unnecessary details."""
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
