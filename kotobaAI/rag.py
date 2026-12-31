
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from kotobaAI.llm import get_llm


# Initialize model and parser

llm = get_llm()
parser = StrOutputParser()


# RAG PROMPT

rag_prompt = ChatPromptTemplate.from_template(
    """
    You are KotobaAI, a Japanese language learning assistant.

    Answer the user's question using ONLY the information
    provided in the context below.

    IMPORTANT RULES:
    - Do not use outside knowledge.
    - Do not invent facts or examples.
    - If the context does not contain the answer,
      respond exactly with:
      "I don't know based on the provided notes."
    - Keep the explanation clear and beginner-friendly.
    - Include the source filename and page number
      when supporting information is available.
    - Do not invent source names or page numbers.

    CONTEXT:
    {context}
    

    QUESTION:
    {question}

    ANSWER:
    """
)


# FORMAT RETRIEVED DOCUMENTS

def format_docs(documents):

    formatted_docs = []

    for doc in documents:

        source = doc.metadata.get("source", "Unknown source")
        page = doc.metadata.get("page")

        if page is None:
            page_info = "Page not available"
        else:
            page_info = f"Page {page}"

        formatted_docs.append(
            f"Source: {source}\n"
            f"{page_info}\n"
            f"Content: {doc.page_content}"
        )

    return "\n\n".join(formatted_docs)


# BUILD RAG CHAIN

def create_rag_chain(retriever):

    rag_chain = (
        RunnablePassthrough.assign(
            retrieved_docs=lambda x: retriever.invoke(x["question"])
        )
        .assign(
            context=lambda x: format_docs(x["retrieved_docs"])
        )
        .assign(
            answer=rag_prompt | llm | parser
        )
    )

    return rag_chain
 

