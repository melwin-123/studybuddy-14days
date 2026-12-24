from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from kotobaAI.llm import get_llm


prompt = ChatPromptTemplate.from_template(
    "Explain {topic} in {level} English."
)

llm = get_llm()
parser = StrOutputParser()

chain = prompt | llm | parser


# Multiple inputs
topics = [
    {"topic": "Hiragana", "level": "simple"},
    {"topic": "Katakana", "level": "simple"},
    {"topic": "Kanji", "level": "simple"}
]


# Execute multiple inputs
responses = chain.batch(topics)


# Display results
for topic, response in zip(topics, responses):
    print("\n" + "=" * 50)
    print(f"TOPIC: {topic['topic']}")
    print("=" * 50)
    print(response)